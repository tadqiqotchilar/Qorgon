import groovy.json.JsonSlurper
import java.util.Properties

plugins { id("com.android.application") }

// o'yinning o'zi: "npm run build" yig'gan dist/ papkasi
val oyin = rootDir.parentFile
val dist = oyin.resolve("dist")
val versiya = (JsonSlurper().parse(oyin.resolve("package.json")) as Map<*, *>)["version"] as String

// Imzo kaliti loyihadan tashqarida turadi (yo'li: tools/apk.sh). Kalitsiz imzolanmagan APK chiqadi.
val kalitFayl = providers.environmentVariable("QORGON_KALIT").orNull?.let { file(it) }

android {
    namespace = "io.github.tadqiqotchilar.qorgon"
    compileSdk = 36
    defaultConfig {
        applicationId = "io.github.tadqiqotchilar.qorgon"
        minSdk = 26
        targetSdk = 36
        versionName = versiya
        versionCode = versiya.split(".").map { it.toInt() }.let { (a, b, c) -> a * 10000 + b * 100 + c }
    }
    sourceSets["main"].assets.directories.add(dist.path)
    androidResources { noCompress += listOf("webp", "mp3", "woff2") }
    compileOptions { sourceCompatibility = JavaVersion.VERSION_17; targetCompatibility = JavaVersion.VERSION_17 }
    // sinov yig'masi telefondagi haqiqiy o'yin yoniga alohida o'rnatiladi
    buildTypes.getByName("debug").applicationIdSuffix = ".sinov"
    if (kalitFayl != null) {
        val k = Properties().apply { kalitFayl.inputStream().use { load(it) } }
        signingConfigs.create("release") {
            storeFile = kalitFayl.resolveSibling(k.getProperty("fayl"))
            storePassword = k.getProperty("parol"); keyAlias = k.getProperty("nom"); keyPassword = k.getProperty("parol")
        }
        buildTypes.getByName("release").signingConfig = signingConfigs.getByName("release")
    }
}

val distBor = tasks.register("distBor") {
    val f = dist.resolve("index.html")
    doLast { if (!f.exists()) throw GradleException("dist/ topilmadi. Avval: npm run build") }
}
tasks.named("preBuild") { dependsOn(distBor) }
