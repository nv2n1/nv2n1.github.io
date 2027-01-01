---
title: "jpackage(1)"
name: "jpackage"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jpackage/"
description: "jpackage – tool for packaging self-contained Java applications."
---

<p>jpackage – tool for packaging self-contained Java applications.</p> <h2>SYNOPSIS</h2>
<p>jpackage [options]</p><dl> 
<dt><i>options</i></dt> 
<dd>Command-line options separated by spaces. See <b>jpackage Options</b>.</dd>
</dl><h2>DESCRIPTION</h2>
<p>The jpackage tool will take as input a Java application and a Java run-time image, and produce a Java application image that includes all the necessary dependencies. It will be able to produce a native package in a platform-specific format, such as an exe on Windows or a dmg on macOS. Each format must be built on the platform it runs on, there is no cross-platform support. The tool will have options that allow packaged applications to be customized in various ways.</p> <h2>JPACKAGE OPTIONS</h2> <h3>Generic Options:</h3>
<dl> 
<dt>@<i>filename</i></dt> 
<dd>Read options from a file.</dd>
</dl> <p>This option can be used multiple times.</p> <dl> 
<dt>--type or -t <i>type</i></dt> 
<dd>The type of package to create</dd>
</dl>
<p>Valid values are: {&quot;app-image&quot;, &quot;exe&quot;, &quot;msi&quot;, &quot;rpm&quot;, &quot;deb&quot;, &quot;pkg&quot;, &quot;dmg&quot;} If this option is not specified a platform dependent default type will be created.</p>
<dl> 
<dt>--app-version <i>version</i></dt> 
<dd>Version of the application and/or package</dd> 
<dt>--copyright <i>copyright</i></dt> 
<dd>Copyright for the application</dd> 
<dt>--description <i>description</i></dt> 
<dd>Description of the application</dd> 
<dt>--help or -h</dt> 
<dd>Print the usage text with a list and description of each valid option for the current platform to the output stream, and exit.</dd> 
<dt>--icon <i>path</i></dt> 
<dd>Path of the icon of the application package</dd>
</dl> <p>(absolute path or relative to the current directory)</p> <dl> 
<dt>--name or -n <i>name</i></dt> 
<dd>Name of the application and/or package</dd> 
<dt>--dest or -d <i>destination</i></dt> 
<dd>Path where generated output file is placed</dd>
</dl> <p>(absolute path or relative to the current directory).</p>
<p>Defaults to the current working directory.</p> <dl> 
<dt>--resource-dir <i>path</i></dt> 
<dd>Path to override jpackage resources</dd>
</dl> <p>(absolute path or relative to the current directory)</p>
<p>Icons, template files, and other resources of jpackage can be over-ridden by adding replacement resources to this directory.</p> <dl> 
<dt>--temp <i>directory</i></dt> 
<dd>Path of a new or empty directory used to create temporary files</dd>
</dl> <p>(absolute path or relative to the current directory)</p>
<p>If specified, the temp dir will not be removed upon the task completion and must be removed manually.</p>
<p>If not specified, a temporary directory will be created and removed upon the task completion.</p> <dl> 
<dt>--vendor <i>vendor</i></dt> 
<dd>Vendor of the application</dd> 
<dt>--verbose</dt> 
<dd>Enables verbose output.</dd> 
<dt>--version</dt> 
<dd>Print the product version to the output stream and exit.</dd>
</dl> <h3>Options for creating the runtime image:</h3>
<dl> 
<dt>--add-modules <i>module-name</i> [,<i>module-name</i>...]</dt> 
<dd>A comma (&quot;,&quot;) separated list of modules to add</dd>
</dl> <p>This module list, along with the main module (if specified) will be passed to jlink as the --add-module argument. If not specified, either just the main module (if --module is specified), or the default set of modules (if --main-jar is specified) are used.</p>
<p>This option can be used multiple times.</p> <dl> 
<dt>--module-path or -p <i>module-path</i> [,<i>module-path</i>...]</dt> 
<dd>A File.pathSeparator separated list of paths</dd>
</dl> <p>Each path is either a directory of modules or the path to a modular jar, and is absolute or relative to the current directory.</p>
<p>This option can be used multiple times.</p> <dl> 
<dt>--jlink-options <i>options</i></dt> 
<dd>A space separated list of options to pass to jlink</dd>
</dl> <p>If not specified, defaults to &quot;--strip-native-commands --strip-debug --no-man-pages --no-header-files&quot;</p>
<p>This option can be used multiple times.</p> <dl> 
<dt>--runtime-image <i>directory</i></dt> 
<dd>Path of the predefined runtime image that will be copied into the application image</dd>
</dl> <p>(absolute path or relative to the current directory)</p>
<p>If --runtime-image is not specified, jpackage will run jlink to create the runtime image using options specified by --jlink-options.</p> <h3>Options for creating the application image:</h3>
<dl> 
<dt>--input or -i <i>directory</i></dt> 
<dd>Path of the input directory that contains the files to be packaged</dd>
</dl> <p>(absolute path or relative to the current directory)</p>
<p>All files in the input directory will be packaged into the application image.</p> <dl> 
<dt>--app-content <i>additional-content</i> [,<i>additional-content</i>...]</dt> 
<dd>A comma separated list of paths to files and/or directories to add to the application payload.</dd>
</dl> <p>This option can be used more than once.</p> <h3>Options for creating the application launcher(s):</h3>
<dl> 
<dt>--add-launcher <i>name</i>=<i>path</i></dt> 
<dd>Name of launcher, and a path to a Properties file that contains a list of key, value pairs</dd>
</dl> <p>(absolute path or relative to the current directory)</p>
<p>The keys &quot;module&quot;, &quot;main-jar&quot;, &quot;main-class&quot;, &quot;description&quot;, &quot;arguments&quot;, &quot;java-options&quot;, &quot;icon&quot;, &quot;launcher-as-service&quot;, &quot;win-console&quot;, &quot;win-shortcut&quot;, &quot;win-menu&quot;, and &quot;linux-shortcut&quot; can be used.</p>
<p>These options are added to, or used to overwrite, the original command line options to build an additional alternative launcher. The main application launcher will be built from the command line options. Additional alternative launchers can be built using this option, and this option can be used multiple times to build multiple additional launchers.</p> <dl> 
<dt>--arguments <i>arguments</i></dt> 
<dd>Command line arguments to pass to the main class if no command line arguments are given to the launcher</dd>
</dl> <p>This option can be used multiple times.</p>
<p>Value can contain substrings that will be expanded at runtime. Two types of such substrings are supported: environment variables and &quot;APPDIR&quot;, &quot;BINDIR&quot;, and &quot;ROOTDIR&quot; tokens.</p>
<p>An expandable substring should be enclosed between the dollar sign character ($) and the first following non-alphanumeric character. Alternatively, it can be enclosed between &quot;${&quot; and &quot;}&quot; substrings.</p>
<p>Expandable substrings are case-sensitive on Unix and case-insensitive on Windows. No string expansion occurs if the referenced environment variable is undefined.</p>
<p>Environment variables with names &quot;APPDIR&quot;, &quot;BINDIR&quot;, and &quot;ROOTDIR&quot; will be ignored, and these expandable substrings will be replaced by values calculated by the app launcher.</p>
<p>Prefix the dollar sign character with the backslash character (\) to prevent substring expansion.</p> <dl> 
<dt>--java-options <i>options</i></dt> 
<dd>Options to pass to the Java runtime</dd>
</dl> <p>This option can be used multiple times.</p>
<p>Value can contain substrings that will be substituted at runtime, such as for the --arguments option.</p> <dl> 
<dt>--main-class <i>class-name</i></dt> 
<dd>Qualified name of the application main class to execute</dd>
</dl> <p>This option can only be used if --main-jar is specified.</p> <dl> 
<dt>--main-jar <i>main-jar</i></dt> 
<dd>The main JAR of the application; containing the main class (specified as a path relative to the input path)</dd>
</dl> <p>Either --module or --main-jar option can be specified but not both.</p> <dl> 
<dt>--module or -m <i>module-name</i>[/<i>main-class</i>]</dt> 
<dd>The main module (and optionally main class) of the application</dd>
</dl> <p>This module must be located on the module path.</p>
<p>When this option is specified, the main module will be linked in the Java runtime image. Either --module or --main-jar option can be specified but not both.</p> <h3>Platform dependent options for creating the application launcher:</h3> <h3>Windows platform options (available only when running on Windows):</h3>
<dl> 
<dt>--win-console</dt> 
<dd>Creates a console launcher for the application, should be specified for application which requires console interactions</dd>
</dl> <h3>macOS platform options (available only when running on macOS):</h3>
<dl> 
<dt>--mac-package-identifier <i>identifier</i></dt> 
<dd>An identifier that uniquely identifies the application for macOS</dd>
</dl> <p>Defaults to the main class name.</p>
<p>May only use alphanumeric (A-Z,a-z,0-9), hyphen (-), and period (.) characters.</p> <dl> 
<dt>--mac-package-name <i>name</i></dt> 
<dd>Name of the application as it appears in the Menu Bar</dd>
</dl> <p>This can be different from the application name.</p>
<p>This name must be less than 16 characters long and be suitable for displaying in the menu bar and the application Info window. Defaults to the application name.</p> <dl> 
<dt>--mac-package-signing-prefix <i>prefix</i></dt> 
<dd>When signing the application package, this value is prefixed to all components that need to be signed that don't have an existing package identifier.</dd> 
<dt>--mac-sign</dt> 
<dd>Request that the package or the predefined application image be signed.</dd> 
<dt>--mac-signing-keychain <i>keychain-name</i></dt> 
<dd>Name of the keychain to search for the signing identity</dd>
</dl> <p>If not specified, the standard keychains are used.</p> <dl> 
<dt>--mac-signing-key-user-name <i>name</i></dt> 
<dd>Team or user name portion in Apple signing identities</dd> 
<dt>--mac-app-store</dt> 
<dd>Indicates that the jpackage output is intended for the Mac App Store.</dd> 
<dt>--mac-entitlements <i>path</i></dt> 
<dd>Path to file containing entitlements to use when signing executables and libraries in the bundle</dd> 
<dt>--mac-app-category <i>category</i></dt> 
<dd>String used to construct LSApplicationCategoryType in application plist</dd>
</dl> <p>The default value is &quot;utilities&quot;.</p> <h3>Options for creating the application package:</h3>
<dl> 
<dt>--about-url <i>url</i></dt> 
<dd>URL of the application's home page</dd> 
<dt>--app-image <i>directory</i></dt> 
<dd>Location of the predefined application image that is used to build an installable package (on all platforms) or to be signed (on macOS)</dd>
</dl> <p>(absolute path or relative to the current directory)</p> <dl> 
<dt>--file-associations <i>path</i></dt> 
<dd>Path to a Properties file that contains list of key, value pairs</dd>
</dl> <p>(absolute path or relative to the current directory)</p>
<p>The keys &quot;extension&quot;, &quot;mime-type&quot;, &quot;icon&quot;, and &quot;description&quot; can be used to describe the association.</p>
<p>This option can be used multiple times.</p> <dl> 
<dt>--install-dir <i>path</i></dt> 
<dd>Absolute path of the installation directory of the application (on macOS or linux), or relative sub-path of the installation directory such as &quot;Program Files&quot; or &quot;AppData&quot; (on Windows)</dd> 
<dt>--license-file <i>path</i></dt> 
<dd>Path to the license file</dd>
</dl> <p>(absolute path or relative to the current directory)</p> <dl> 
<dt>--runtime-image <i>path</i></dt> 
<dd>Path of the predefined runtime image to install</dd>
</dl> <p>(absolute path or relative to the current directory)</p>
<p>Option is required when creating a runtime installer.</p> <dl> 
<dt>--launcher-as-service</dt> 
<dd>Request to create an installer that will register the main application launcher as a background service-type application.</dd>
</dl> <h3>Platform dependent options for creating the application package:</h3> <h3>Windows platform options (available only when running on Windows):</h3>
<dl> 
<dt>--win-dir-chooser</dt> 
<dd>Adds a dialog to enable the user to choose a directory in which the product is installed.</dd> 
<dt>--win-help-url <i>url</i></dt> 
<dd>URL where user can obtain further information or technical support</dd> 
<dt>--win-menu</dt> 
<dd>Request to add a Start Menu shortcut for this application</dd> 
<dt>--win-menu-group <i>menu-group-name</i></dt> 
<dd>Start Menu group this application is placed in</dd> 
<dt>--win-per-user-install</dt> 
<dd>Request to perform an install on a per-user basis</dd> 
<dt>--win-shortcut</dt> 
<dd>Request to create a desktop shortcut for this application</dd> 
<dt>--win-shortcut-prompt</dt> 
<dd>Adds a dialog to enable the user to choose if shortcuts will be created by installer</dd> 
<dt>--win-update-url <i>url</i></dt> 
<dd>URL of available application update information</dd> 
<dt>--win-upgrade-uuid <i>id</i></dt> 
<dd>UUID associated with upgrades for this package</dd>
</dl> <h3>Linux platform options (available only when running on Linux):</h3>
<dl> 
<dt>--linux-package-name <i>name</i></dt> 
<dd>Name for Linux package</dd>
</dl> <p>Defaults to the application name.</p> <dl> 
<dt>--linux-deb-maintainer <i>email-address</i></dt> 
<dd>Maintainer for .deb bundle</dd> 
<dt>--linux-menu-group <i>menu-group-name</i></dt> 
<dd>Menu group this application is placed in</dd> 
<dt>--linux-package-deps <i>package-dep-string</i></dt> 
<dd>Required packages or capabilities for the application</dd> 
<dt>--linux-rpm-license-type <i>type</i></dt> 
<dd>Type of the license (&quot;License: <i>value</i>&quot; of the RPM .spec)</dd> 
<dt>--linux-app-release <i>release</i></dt> 
<dd>Release value of the RPM &lt;name&gt;.spec file or Debian revision value of the DEB control file</dd> 
<dt>--linux-app-category <i>category-value</i></dt> 
<dd>Group value of the RPM &lt;name&gt;.spec file or Section value of DEB control file</dd> 
<dt>--linux-shortcut</dt> 
<dd>Creates a shortcut for the application.</dd>
</dl> <h3>macOS platform options (available only when running on macOS):</h3>
<dl> 
<dt>--mac-dmg-content <i>additional-content</i> [,<i>additional-content</i>...]</dt> 
<dd>Include all the referenced content in the dmg.</dd>
</dl> <p>This option can be used more than once.</p> <h2>JPACKAGE EXAMPLES</h2>
<dl> 
 
<dd> <pre>Generate an application package suitable for the host system:
    </pre> </dd> 
 
<dd> <pre>For a modular application:
    jpackage -n name -p modulePath -m moduleName/className
For a non-modular application:
    jpackage -i inputDir -n name \
        --main-class className --main-jar myJar.jar
From a pre-built application image:
    jpackage -n name --app-image appImageDir
    </pre> </dd> 
 
<dd> <pre>Generate an application image:
    </pre> </dd> 
 
<dd> <pre>For a modular application:
    jpackage --type app-image -n name -p modulePath \
        -m moduleName/className
For a non-modular application:
    jpackage --type app-image -i inputDir -n name \
        --main-class className --main-jar myJar.jar
To provide your own options to jlink, run jlink separately:
    jlink --output appRuntimeImage -p modulePath \
        --add-modules moduleName \
        --no-header-files [&lt;additional jlink options&gt;...]
    jpackage --type app-image -n name \
        -m moduleName/className --runtime-image appRuntimeImage
    </pre> </dd> 
 
<dd> <pre>Generate a Java runtime package:
    </pre> </dd> 
 
<dd> <pre>jpackage -n name --runtime-image &lt;runtime-image&gt;
    </pre> </dd> 
 
<dd> <pre>Sign the predefined application image (on macOS):
    </pre> </dd> 
 
<dd> <pre>jpackage --type app-image --app-image &lt;app-image&gt; \
    --mac-sign [&lt;additional signing options&gt;...]
Note: the only additional options that are permitted in this mode are:
      the set of additional mac signing options and --verbose
    </pre> </dd>
</dl> <h2>JPACKAGE AND JLINK</h2>
<p>jpackage will use jlink to create Java Runtime unless the --runtime-image option is used. The created Java Runtime image on Windows will include MS runtime libraries bundled with the JDK. If MS runtime libraries of a different version are needed for the application, the user will need to add/replace those themselves.</p> <h2>JPACKAGE RESOURCE DIRECTORY</h2>
<p>Icons, template files, and other resources of jpackage can be over-ridden by adding replacement resources to this directory. jpackage will lookup files by specific names in the resource directory.</p> <h3>Resource directory files considered only when running on Linux:</h3>
<dl> 
<dt>&lt;launcher-name&gt;.png</dt> 
<dd>Application launcher icon</dd>
</dl> <p>Default resource is <i>JavaApp.png</i></p> <dl> 
<dt>&lt;launcher-name&gt;.desktop</dt> 
<dd>A desktop file to be used with xdg-desktop-menu command</dd>
</dl> <p>Considered with application launchers registered for file associations and/or have an icon</p>
<p>Default resource is <i>template.desktop</i></p> <h3>Resource directory files considered only when building Linux DEB/RPM installer:</h3>
<dl> 
<dt>&lt;package-name&gt;-&lt;launcher-name&gt;.service</dt> 
<dd>systemd unit file for application launcher registered as a background service-type application</dd>
</dl> <p>Default resource is <i>unit-template.service</i></p> <h3>Resource directory files considered only when building Linux RPM installer:</h3>
<dl> 
<dt>&lt;package-name&gt;.spec</dt> 
<dd>RPM spec file</dd>
</dl> <p>Default resource is <i>template.spec</i></p> <h3>Resource directory files considered only when building Linux DEB installer:</h3>
<dl> 
<dt>control</dt> 
<dd>Control file</dd>
</dl> <p>Default resource is <i>template.control</i></p> <dl> 
<dt>copyright</dt> 
<dd>Copyright file</dd>
</dl> <p>Default resource is <i>template.copyright</i></p> <dl> 
<dt>preinstall</dt> 
<dd>Pre-install shell script</dd>
</dl> <p>Default resource is <i>template.preinstall</i></p> <dl> 
<dt>prerm</dt> 
<dd>Pre-remove shell script</dd>
</dl> <p>Default resource is <i>template.prerm</i></p> <dl> 
<dt>postinstall</dt> 
<dd>Post-install shell script</dd>
</dl> <p>Default resource is <i>template.postinstall</i></p> <dl> 
<dt>postrm</dt> 
<dd>Post-remove shell script</dd>
</dl> <p>Default resource is <i>template.postrm</i></p> <h3>Resource directory files considered only when running on Windows:</h3>
<dl> 
<dt>&lt;launcher-name&gt;.ico</dt> 
<dd>Application launcher icon</dd>
</dl> <p>Default resource is <i>JavaApp.ico</i></p> <dl> 
<dt>&lt;launcher-name&gt;.properties</dt> 
<dd>Properties file for application launcher executable</dd>
</dl> <p>Default resource is <i>WinLauncher.template</i></p> <h3>Resource directory files considered only when building Windows MSI/EXE installer:</h3>
<dl> 
<dt>&lt;application-name&gt;-post-image.wsf</dt> 
<dd>A Windows Script File (WSF) to run after building application image</dd> 
<dt>main.wxs</dt> 
<dd>Main WiX project file</dd>
</dl> <p>Default resource is <i>main.wxs</i></p> <dl> 
<dt>overrides.wxi</dt> 
<dd>Overrides WiX project file</dd>
</dl> <p>Default resource is <i>overrides.wxi</i></p> <dl> 
<dt>service-installer.exe</dt> 
<dd>Service installer executable</dd>
</dl> <p>Considered if some application launchers are registered as background service-type applications</p> <dl> 
<dt>&lt;launcher-name&gt;-service-install.wxi</dt> 
<dd>Service installer WiX project file</dd>
</dl> <p>Considered if some application launchers are registered as background service-type applications</p>
<p>Default resource is <i>service-install.wxi</i></p> <dl> 
<dt>&lt;launcher-name&gt;-service-config.wxi</dt> 
<dd>Service installer WiX project file</dd>
</dl> <p>Considered if some application launchers are registered as background service-type applications</p>
<p>Default resource is <i>service-config.wxi</i></p> <dl> 
<dt>InstallDirNotEmptyDlg.wxs</dt> 
<dd>WiX project file for installer UI dialog checking installation directory doesn't exist or is empty</dd>
</dl> <p>Default resource is <i>InstallDirNotEmptyDlg.wxs</i></p> <dl> 
<dt>ShortcutPromptDlg.wxs</dt> 
<dd>WiX project file for installer UI dialog configuring shortcuts</dd>
</dl> <p>Default resource is <i>ShortcutPromptDlg.wxs</i></p> <dl> 
<dt>bundle.wxf</dt> 
<dd>WiX project file with the hierarchy of components of application image</dd> 
<dt>ui.wxf</dt> 
<dd>WiX project file for installer UI</dd> 
<dt>os-condition.wxf</dt> 
<dd>WiX project file with the condition to block installation on older versions of Windows</dd>
</dl> <p>Default resource is <i>os-condition.wxf</i></p> <dl> 
<dt>wix-conv.xsl</dt> 
<dd>WiX source code converter. Used for converting WiX sources from WiX v3 to v4 schema when WiX v4 or newer is used</dd>
</dl> <p>Default resource is <i>wix3-to-wix4-conv.xsl</i></p> <h3>Resource directory files considered only when building Windows EXE installer:</h3>
<dl> 
<dt>WinInstaller.properties</dt> 
<dd>Properties file for the installer executable</dd>
</dl> <p>Default resource is <i>WinInstaller.template</i></p> <dl> 
<dt>&lt;package-name&gt;-post-msi.wsf</dt> 
<dd>A Windows Script File (WSF) to run after building embedded MSI installer for EXE installer</dd> 
<dt>installer.exe</dt> 
<dd>Executable wrapper for MSI installer</dd>
</dl> <p>Default resource is <i>msiwrapper.exe</i></p> <h3>Resource directory files considered only when running on macOS:</h3>
<dl> 
<dt>&lt;launcher-name&gt;.icns</dt> 
<dd>Application launcher icon</dd>
</dl> <p>Default resource is <i>JavaApp.icns</i></p> <dl> 
<dt>Info.plist</dt> 
<dd>Application property list file</dd>
</dl> <p>Default resource is <i>Info-lite.plist.template</i></p> <dl> 
<dt>Runtime-Info.plist</dt> 
<dd>Java Runtime property list file</dd>
</dl> <p>Default resource is <i>Runtime-Info.plist.template</i></p> <dl> 
<dt>&lt;application-name&gt;.entitlements</dt> 
<dd>Signing entitlements property list file</dd>
</dl> <p>Default resource is <i>sandbox.plist</i></p> <h3>Resource directory files considered only when building macOS PKG/DMG installer:</h3>
<dl> 
<dt>&lt;package-name&gt;-post-image.sh</dt> 
<dd>Shell script to run after building application image</dd>
</dl> <h3>Resource directory files considered only when building macOS PKG installer:</h3>
<dl> 
<dt>uninstaller</dt> 
<dd>Uninstaller shell script</dd>
</dl> <p>Considered if some application launchers are registered as background service-type applications</p>
<p>Default resource is <i>uninstall.command.template</i></p> <dl> 
<dt>preinstall</dt> 
<dd>Pre-install shell script</dd>
</dl> <p>Default resource is <i>preinstall.template</i></p> <dl> 
<dt>postinstall</dt> 
<dd>Post-install shell script</dd>
</dl> <p>Default resource is <i>postinstall.template</i></p> <dl> 
<dt>services-preinstall</dt> 
<dd>Pre-install shell script for services package</dd>
</dl> <p>Considered if some application launchers are registered as background service-type applications</p>
<p>Default resource is <i>services-preinstall.template</i></p> <dl> 
<dt>services-postinstall</dt> 
<dd>Post-install shell script for services package</dd>
</dl> <p>Considered if some application launchers are registered as background service-type applications</p>
<p>Default resource is <i>services-postinstall.template</i></p> <dl> 
<dt>&lt;package-name&gt;-background.png</dt> 
<dd>Background image</dd>
</dl> <p>Default resource is <i>background_pkg.png</i></p> <dl> 
<dt>&lt;package-name&gt;-background-darkAqua.png</dt> 
<dd>Dark background image</dd>
</dl> <p>Default resource is <i>background_pkg.png</i></p> <dl> 
<dt>product-def.plist</dt> 
<dd>Package property list file</dd>
</dl> <p>Default resource is <i>product-def.plist</i></p> <dl> 
<dt>&lt;package-name&gt;-&lt;launcher-name&gt;.plist</dt> 
<dd>launchd property list file for application launcher registered as a background service-type application</dd>
</dl> <p>Default resource is <i>launchd.plist.template</i></p> <h3>Resource directory files considered only when building macOS DMG installer:</h3>
<dl> 
<dt>&lt;package-name&gt;-dmg-setup.scpt</dt> 
<dd>Setup AppleScript script</dd>
</dl> <p>Default resource is <i>DMGsetup.scpt</i></p> <dl> 
<dt>&lt;package-name&gt;-license.plist</dt> 
<dd>License property list file</dd>
</dl> <p>Default resource is <i>lic_template.plist</i></p> <dl> 
<dt>&lt;package-name&gt;-background.tiff</dt> 
<dd>Background image</dd>
</dl> <p>Default resource is <i>background_dmg.tiff</i></p> <dl> 
<dt>&lt;package-name&gt;-volume.icns</dt> 
<dd>Volume icon</dd>
</dl> <p>Default resource is <i>JavaApp.icns</i></p>
