---

title: "java(1)"
name: "java"
section: "1"
letter: "j"
url: "/docs/linux/man/1-java/"
description: "java – launch a Java application"
---

<p>java – launch a Java application</p> <h2>SYNOPSIS</h2>
<p>To launch a class file:</p><p>java [options] mainclass [args ...]</p><p>To launch the main class in a JAR file:</p><p>java [options] -jar jarfile [args ...]</p><p>To launch the main class in a module:</p><p>java [options] -m module[/mainclass] [args ...]</p><p>or</p><p>java [options] --module module[/mainclass] [args ...]</p><p>To launch a source-file program:</p><p>java [options] source-file [args ...]</p><dl> 
<dt><i>options</i></dt> 
<dd>Optional: Specifies command-line options separated by spaces. See <b>Overview of Java Options</b> for a description of available options.</dd> 
<dt><i>mainclass</i></dt> 
<dd>Specifies the name of the class to be launched. Command-line entries following classname are the arguments for the main method.</dd> 
<dt>-jar <i>jarfile</i></dt> 
<dd>Executes a program encapsulated in a JAR file. The <i>jarfile</i> argument is the name of a JAR file with a manifest that contains a line in the form Main-Class:<i>classname</i> that defines the class with the public static void main(String[] args) method that serves as your application's starting point. When you use -jar, the specified JAR file is the source of all user classes, and other class path settings are ignored. If you're using JAR files, then see <b>jar</b>.</dd> 
<dt>-m or --module <i>module</i>[/<i>mainclass</i>]</dt> 
<dd>Executes the main class in a module specified by <i>mainclass</i> if it is given, or, if it is not given, the value in the <i>module</i>. In other words, <i>mainclass</i> can be used when it is not specified by the module, or to override the value when it is specified.</dd>
</dl><p>See Standard Options for Java.</p><dl> 
<dt><i>source-file</i></dt> 
<dd>Only used to launch a source-file program. Specifies the source file that contains the main class when using source-file mode. See <b>Using Source-File Mode to Launch Source-Code Programs</b></dd> 
<dt><i>args</i> ...</dt> 
<dd>Optional: Arguments following <i>mainclass</i>, <i>source-file</i>, -jar <i>jarfile</i>, and -m or --module <i>module</i>/<i>mainclass</i> are passed as arguments to the main class.</dd>
</dl><h2>DESCRIPTION</h2>
<p>The java command starts a Java application. It does this by starting the Java Virtual Machine (JVM), loading the specified class, and calling that class's main() method. The method must be declared public and static, it must not return any value, and it must accept a String array as a parameter. The method declaration has the following form:</p> <p>public static void main(String[] args)</p> <p>In source-file mode, the java command can launch a class declared in a source file. See <b>Using Source-File Mode to Launch Source-Code Programs</b> for a description of using the source-file mode.</p> <p><b>Note:</b> You can use the JDK_JAVA_OPTIONS launcher environment variable to prepend its content to the actual command line of the java launcher. See <b>Using the JDK_JAVA_OPTIONS Launcher Environment Variable</b>.</p> <p>By default, the first argument that isn't an option of the java command is the fully qualified name of the class to be called. If -jar is specified, then its argument is the name of the JAR file containing class and resource files for the application. The startup class must be indicated by the Main-Class manifest header in its manifest file.</p>
<p>Arguments after the class file name or the JAR file name are passed to the main() method.</p> <h3>javaw</h3>
<p><b>Windows:</b> The javaw command is identical to java, except that with javaw there's no associated console window. Use javaw when you don't want a command prompt window to appear. The javaw launcher will, however, display a dialog box with error information if a launch fails.</p> <h2>USING SOURCE-FILE MODE TO LAUNCH SOURCE-CODE PROGRAMS</h2>
<p>To launch a class declared in a source file, run the java launcher in source-file mode. Entering source-file mode is determined by two items on the java command line:</p>
<ul> <li>The first item on the command line that is not an option or part of an option. In other words, the item in the command line that would otherwise be the main class name.</li> <li>The --source <i>version</i> option, if present.</li>
</ul>
<p>If the class identifies an existing file that has a .java extension, or if the --source option is specified, then source-file mode is selected. The source file is then compiled and run. The --source option can be used to specify the source <i>version</i> or <i>N</i> of the source code. This determines the API that can be used. When you set --source <i>N</i>, you can only use the public API that was defined in JDK <i>N</i>.</p> <p><b>Note:</b> The valid values of <i>N</i> change for each release, with new values added and old values removed. You'll get an error message if you use a value of <i>N</i> that is no longer supported. The supported values of <i>N</i> are the current Java SE release (25) and a limited number of previous releases, detailed in the command-line help for javac, under the --source and --release options.</p> <p>If the file does not have the .java extension, the --source option must be used to tell the java command to use the source-file mode. The --source option is used for cases when the source file is a &quot;script&quot; to be executed and the name of the source file does not follow the normal naming conventions for Java source files.</p>
<p>In source-file mode, the effect is as though the source file is compiled into memory, and the first class found in the source file is executed. Any arguments placed after the name of the source file in the original command line are passed to the compiled class when it is executed.</p>
<p>For example, if a file were named HelloWorld.java and contained a class named HelloWorld, then the source-file mode command to launch the class would be:</p> <p>java HelloWorld.java</p> <p>This use of source-file mode is informally equivalent to using the following two commands:</p>
<dl> 
 
<dd> <pre>javac -d &lt;memory&gt; --source-path &lt;source-root&gt; HelloWorld.java
java --class-path &lt;memory&gt; HelloWorld
    </pre> </dd>
</dl>
<p>where &lt;source-root&gt; is computed</p>
<p><b>In source-file mode, any additional command-line options are</b> <b>processed as follows:</b></p>
<dl> 
<dt>•</dt> 
<dd>The launcher scans the options specified before the source file for any that are relevant in order to compile the source file.</dd>
</dl> <p>This includes: --class-path, --module-path, --add-exports, --add-modules, --limit-modules, --patch-module, --upgrade-module-path, and any variant forms of those options. It also includes the new --enable-preview option, described in JEP 12.</p> <ul> <li>No provision is made to pass any additional options to the compiler, such as -processor or -Werror.</li> <li>Command-line argument files (@-files) may be used in the standard way. Long lists of arguments for either the VM or the program being invoked may be placed in files specified on the command-line by prefixing the filename with an @ character.</li>
</ul>
<p><b>In source-file mode, compilation proceeds as follows:</b></p>
<ul> <li>Any command-line options that are relevant to the compilation environment are taken into account. These include: --class-path/-classpath/-cp, --module-path/-p, --add-exports, --add-modules, --limit-modules, --patch-module, --upgrade-module-path, --enable-preview.</li> <li>The root of the source tree, &lt;source-root&gt; is computed from the package of the class being launched. For example, if HelloWorld.java declared its classes to be in the hello package, then the file HelloWorld.java is expected to reside in the directory somedir/hello/. In this case, somedir is computed to be the root of the source tree.</li> <li>The root of the source tree serves as the source-path for compilation, so that other source files found in that tree and are needed by HelloWorld could be compiled.</li> <li>Annotation processing is disabled, as if -proc:none is in effect.</li> <li>If a version is specified, via the --source option, the value is used as the argument for an implicit --release option for the compilation. This sets both the source version accepted by compiler and the system API that may be used by the code in the source file.</li> <li>If --enable-preview is specified, the --source N arguments can be omitted. If the Java runtime version is N, then --release N is implied when compiling source files.</li> <li>If a module-info.java file exists in the &lt;source-root&gt; directory, its module declaration is used to define a named module that will contain all the classes compiled from .java files in the source tree. If module-info.java does not exist, all the classes compiled from source files will be compiled in the context of the unnamed module.</li> <li>The source file that is launched should contain one or more top-level classes, the first of which is taken as the class to be executed.</li> <li>For the source file that is launched, the compiler does not enforce the optional restriction defined at the end of JLS 7.6, that a type in a named package should exist in a file whose name is composed from the type name followed by the .java extension.</li> <li>If a source file contains errors, appropriate error messages are written to the standard error stream, and the launcher exits with a non-zero exit code.</li>
</ul>
<p><b>In source-file mode, execution proceeds as follows:</b></p>
<ul> <li>The class to be executed is the first top-level class found in the source file. It must contain a declaration of an entry main method.</li> <li>The compiled classes are loaded by a custom class loader, that delegates to the application class loader. This implies that classes appearing on the application class path cannot refer to any classes declared in source files.</li> <li>If a module-info.java file exists in the &lt;source-root&gt; directory, then all the classes compiled from .java files in the source tree will be in that module, which will serve as the root module for the execution of the program. If module-info.java does not exist, the compiled classes are executed in the context of an unnamed module, as though --add-modules=ALL-DEFAULT is in effect. This is in addition to any other --add-module options that may be have been specified on the command line.</li> <li>Any arguments appearing after the name of the file on the command line are passed to the main method in the obvious way.</li> <li>It is an error if there is a class on the application class path whose name is the same as that of the class to be executed.</li>
</ul>
<p>See <b>JEP 458: Launch Multi-File Source-Code Programs</b> [https://openjdk.org/jeps/458] for complete details.</p> <h2>USING THE JDK_JAVA_OPTIONS LAUNCHER ENVIRONMENT VARIABLE</h2>
<p>JDK_JAVA_OPTIONS prepends its content to the options parsed from the command line. The content of the JDK_JAVA_OPTIONS environment variable is a list of arguments separated by white-space characters (as determined by isspace()). These are prepended to the command line arguments passed to java launcher. The encoding requirement for the environment variable is the same as the java command line on the system. JDK_JAVA_OPTIONS environment variable content is treated in the same manner as that specified in the command line.</p>
<p>Single (') or double (&quot;) quotes can be used to enclose arguments that contain whitespace characters. All content between the open quote and the first matching close quote are preserved by simply removing the pair of quotes. In case a matching quote is not found, the launcher will abort with an error message. @-files are supported as they are specified in the command line. Any wildcard literal * in the JDK_JAVA_OPTIONS environment variable content isn't expanded and is passed as-is to the starting VM. In order to mitigate potential misuse of JDK_JAVA_OPTIONS behavior, options that specify the main class (such as -jar) or cause the java launcher to exit without executing the main class (such as -h) are disallowed in the environment variable. If any of these options appear in the environment variable, the launcher will abort with an error message. When JDK_JAVA_OPTIONS is set, the launcher prints a message to stderr as a reminder.</p>
<p><b>Example:</b></p>
<dl> 
 
<dd> <pre>$ export JDK_JAVA_OPTIONS='-g @file1 -Dprop=value @file2 -Dws.prop=&quot;white spaces&quot;'
$ java -Xint @file3
    </pre> </dd>
</dl>
<p>is equivalent to the command line:</p>
<dl> 
 
<dd> <pre>java -g @file1 -Dprop=value @file2 -Dws.prop=&quot;white spaces&quot; -Xint @file3
    </pre> </dd>
</dl> <h2>OVERVIEW OF JAVA OPTIONS</h2>
<p>The java command supports a wide range of options in the following categories:</p>
<ul> <li><b>Standard Options for Java</b>: Options guaranteed to be supported by all implementations of the Java Virtual Machine (JVM). They're used for common actions, such as checking the version of the JRE, setting the class path, enabling verbose output, and so on.</li> <li><b>Extra Options for Java</b>: General purpose options that are specific to the Java HotSpot Virtual Machine. They aren't guaranteed to be supported by all JVM implementations, and are subject to change. These options start with -X.</li>
</ul>
<p>The advanced options aren't recommended for casual use. These are developer options used for tuning specific areas of the Java HotSpot Virtual Machine operation that often have specific system requirements and may require privileged access to system configuration parameters. Several examples of performance tuning are provided in <b>Performance</b> <b>Tuning Examples</b>. These options aren't guaranteed to be supported by all JVM implementations and are subject to change. Advanced options start with -XX.</p>
<ul> <li><b>Advanced Runtime Options for Java</b>: Control the runtime behavior of the Java HotSpot VM.</li> <li><b>Advanced JIT Compiler Options for java</b>: Control the dynamic just-in-time (JIT) compilation performed by the Java HotSpot VM.</li> <li><b>Advanced Serviceability Options for Java</b>: Enable gathering system information and performing extensive debugging.</li> <li><b>Advanced Garbage Collection Options for Java</b>: Control how garbage collection (GC) is performed by the Java HotSpot</li>
</ul>
<p>Boolean options are used to either enable a feature that's disabled by default or disable a feature that's enabled by default. Such options don't require a parameter. Boolean -XX options are enabled using the plus sign (-XX:+<i>OptionName</i>) and disabled using the minus sign (-XX:-<i>OptionName</i>).</p>
<p>For options that require an argument, the argument may be separated from the option name by a space, a colon (:), or an equal sign (=), or the argument may directly follow the option (the exact syntax differs for each option). If you're expected to specify the size in bytes, then you can use no suffix, or use the suffix k or K for kilobytes (KB), m or M for megabytes (MB), or g or G for gigabytes (GB). For example, to set the size to 8 GB, you can specify either 8g, 8192m, 8388608k, or 8589934592 as the argument. If you are expected to specify the percentage, then use a number from 0 to 1. For example, specify 0.25 for 25%.</p>
<p>The following sections describe the options that are deprecated, obsolete, and removed:</p>
<ul> <li><b>Deprecated Java Options</b>: Accepted and acted upon --- a warning is issued when they're used.</li> <li><b>Obsolete Java Options</b>: Accepted but ignored --- a warning is issued when they're used.</li> <li><b>Removed Java Options</b>: Removed --- using them results in an error.</li>
</ul> <h2>STANDARD OPTIONS FOR JAVA</h2>
<p>These are the most commonly used options supported by all implementations of the JVM.</p> <p><b>Note:</b> To specify an argument for a long option, you can use either --<i>name</i>=<i>value</i> or --<i>name</i> <i>value</i>.</p> <dl> 
<dt>-agentlib:<i>libname</i>[=<i>options</i>]</dt> 
<dd>Loads the specified native agent library. After the library name, a comma-separated list of options specific to the library can be used. If the option -agentlib:foo is specified, then the JVM attempts to load the library named foo using the platform specific naming conventions and locations:</dd>
</dl> <ul> <li><b>Linux and other POSIX-like platforms:</b> The JVM attempts to load the library named libfoo.so in the location specified by the LD_LIBRARY_PATH system variable.</li> <li><b>macOS:</b> The JVM attempts to load the library named libfoo.dylib in the location specified by the DYLD_LIBRARY_PATH system variable.</li> <li><b>Windows:</b> The JVM attempts to load the library named foo.dll in the location specified by the PATH system variable.</li>
</ul> <p>The following example shows how to load the Java Debug Wire Protocol (JDWP) library and listen for the socket connection on port 8000, suspending the JVM before the main class loads:</p> <p>-agentlib:jdwp=transport=dt_socket,server=y,address=8000</p> <dl> 
<dt>-agentpath:<i>pathname</i>[=<i>options</i>]</dt> 
<dd>Loads the native agent library specified by the absolute path name. This option is equivalent to -agentlib but uses the full path and file name of the library.</dd> 
<dt>--class-path <i>classpath</i>, -classpath <i>classpath</i>, or -cp <i>classpath</i></dt> 
<dd>Specifies a list of directories, JAR files, and ZIP archives to search for class files.</dd>
</dl>
<p>On Windows, semicolons (;) separate entities in this list; on other platforms it is a colon (:). Specifying <i>classpath</i> overrides any setting of the CLASSPATH environment variable. If the class path option isn't used and <i>classpath</i> isn't set, then the user class path consists of the current directory (.). As a special convenience, a class path element that contains a base name of an asterisk (*) is considered equivalent to specifying a list of all the files in the directory with the extension .jar or .JAR . A Java program can't tell the difference between the two invocations. For example, if the directory mydir contains a.jar and b.JAR, then the class path element mydir/* is expanded to A.jar:b.JAR, except that the order of JAR files is unspecified. All .jar files in the specified directory, even hidden ones, are included in the list. A class path entry consisting of an asterisk (*) expands to a list of all the jar files in the current directory. The CLASSPATH environment variable, where defined, is similarly expanded. Any class path wildcard expansion that occurs before the Java VM is started. Java programs never see wildcards that aren't expanded except by querying the environment, such as by calling System.getenv(&quot;CLASSPATH&quot;).</p>
<dl> 
<dt>--disable-@files</dt> 
<dd>Can be used anywhere on the command line, including in an argument file, to prevent further @filename expansion. This option stops expanding @-argfiles after the option.</dd> 
<dt>--enable-preview</dt> 
<dd>Allows classes to depend on <b>preview features</b> [https://docs.oracle.com/en/java/javase/12/language/index.html#JSLAN-GUID-5A82FE0E-0CA4-4F1F-B075-564874FE2823] of the release.</dd> 
<dt>--enable-native-access <i>module</i>[,<i>module</i>...]</dt> 
<dd>Native access involves access to code or data outside the Java runtime. This is generally unsafe and, if done incorrectly, might crash the JVM or result in memory corruption. Native access can occur as a result of calling a method that is either <b>restricted</b> [https://openjdk.org/jeps/454#Safety], or native. This option allows code in the specified modules to perform native access. Native access occurring in a module that has not been explicitly enabled is deemed <i>illegal</i>.</dd>
</dl>
<p><i>module</i> can be a module name, or ALL-UNNAMED to indicate code on the class path.</p>
<dl> 
<dt>---illegal-native-access=<i>parameter</i></dt> 
<dd>This option specifies a mode for how illegal native access is handled:</dd>
</dl> <p><b>Note:</b> This option will be removed in a future release.</p> <ul> <li>allow: This mode allows illegal native access in all modules, without any warings.</li> <li>warn: This mode is identical to allow except that a warning message is issued for the first illegal native access found in a module. This mode is the default for the current JDK but will change in a future release.</li> <li>deny: This mode disables illegal native access. That is, any illegal native access causes an IllegalCallerException. This mode will become the default in a future release. To verify that your application is ready for a future version of the JDK, run it with --illegal-native-access=deny along with any necessary --enable-native-access options.</li>
</ul> <dl> 
<dt>--finalization=<i>value</i></dt> 
<dd>Controls whether the JVM performs finalization of objects. Valid values are &quot;enabled&quot; and &quot;disabled&quot;. Finalization is enabled by default, so the value &quot;enabled&quot; does nothing. The value &quot;disabled&quot; disables finalization, so that no finalizers are invoked.</dd> 
<dt>--module-path <i>modulepath</i>... or -p <i>modulepath</i></dt> 
<dd>Specifies where to find application modules with a list of path elements. The elements of a module path can be a file path to a module or a directory containing modules. Each module is either a modular JAR or an exploded-module directory.</dd>
</dl>
<p>On Windows, semicolons (;) separate path elements in this list; on other platforms it is a colon (:).</p>
<dl> 
<dt>--upgrade-module-path <i>modulepath</i>...</dt> 
<dd>Specifies where to find module replacements of upgradeable modules in the runtime image with a list of path elements. The elements of a module path can be a file path to a module or a directory containing modules. Each module is either a modular JAR or an exploded-module directory.</dd>
</dl>
<p>On Windows, semicolons (;) separate path elements in this list; on other platforms it is a colon (:).</p>
<dl> 
<dt>--add-modules <i>module</i>[,<i>module</i>...]</dt> 
<dd>Specifies the root modules to resolve in addition to the initial module. <i>module</i> can also be ALL-DEFAULT, ALL-SYSTEM, and ALL-MODULE-PATH.</dd> 
<dt>--list-modules</dt> 
<dd>Lists the observable modules and then exits.</dd> 
<dt>-d <i>module_name</i> or --describe-module <i>module_name</i></dt> 
<dd>Describes a specified module and then exits.</dd> 
<dt>--dry-run</dt> 
<dd>Creates the VM but doesn't execute the main method. This --dry-run option might be useful for validating the command-line options such as the module system configuration.</dd> 
<dt>--validate-modules</dt> 
<dd>Validates all modules and exit. This option is helpful for finding conflicts and other errors with modules on the module path.</dd> 
<dt>-D<i>property</i>=<i>value</i></dt> 
<dd>Sets a system property value. The <i>property</i> variable is a string with no spaces that represents the name of the property. The <i>value</i> variable is a string that represents the value of the property. If <i>value</i> is a string with spaces, then enclose it in quotation marks (for example -Dfoo=&quot;foo bar&quot;).</dd> 
<dt>-disableassertions[:[<i>packagename</i>]...|:<i>classname</i>] or -da[:[<i>packagename</i>]...|:<i>classname</i>]</dt> 
<dd>Disables assertions. By default, assertions are disabled in all packages and classes. With no arguments, -disableassertions (-da) disables assertions in all packages and classes. With the <i>packagename</i> argument ending in ..., the switch disables assertions in the specified package and any subpackages. If the argument is simply ..., then the switch disables assertions in the unnamed package in the current working directory. With the <i>classname</i> argument, the switch disables assertions in the specified class.</dd>
</dl>
<p>The -disableassertions (-da) option applies to all class loaders and to system classes (which don't have a class loader). There's one exception to this rule: If the option is provided with no arguments, then it doesn't apply to system classes. This makes it easy to disable assertions in all classes except for system classes. The -disablesystemassertions option enables you to disable assertions in all system classes. To explicitly enable assertions in specific packages or classes, use the -enableassertions (-ea) option. Both options can be used at the same time. For example, to run the MyClass application with assertions enabled in the package com.wombat.fruitbat (and any subpackages) but disabled in the class com.wombat.fruitbat.Brickbat, use the following command:</p>
<p>java -ea:com.wombat.fruitbat... -da:com.wombat.fruitbat.Brickbat MyClass</p> <dl> 
<dt>-disablesystemassertions or -dsa</dt> 
<dd>Disables assertions in all system classes.</dd> 
<dt>-enableassertions[:[<i>packagename</i>]...|:<i>classname</i>] or -ea[:[<i>packagename</i>]...|:<i>classname</i>]</dt> 
<dd>Enables assertions. By default, assertions are disabled in all packages and classes. With no arguments, -enableassertions (-ea) enables assertions in all packages and classes. With the <i>packagename</i> argument ending in ..., the switch enables assertions in the specified package and any subpackages. If the argument is simply ..., then the switch enables assertions in the unnamed package in the current working directory. With the <i>classname</i> argument, the switch enables assertions in the specified class.</dd>
</dl>
<p>The -enableassertions (-ea) option applies to all class loaders and to system classes (which don't have a class loader). There's one exception to this rule: If the option is provided with no arguments, then it doesn't apply to system classes. This makes it easy to enable assertions in all classes except for system classes. The -enablesystemassertions option provides a separate switch to enable assertions in all system classes. To explicitly disable assertions in specific packages or classes, use the -disableassertions (-da) option. If a single command contains multiple instances of these switches, then they're processed in order, before loading any classes. For example, to run the MyClass application with assertions enabled only in the package com.wombat.fruitbat (and any subpackages) but disabled in the class com.wombat.fruitbat.Brickbat, use the following command:</p>
<p>java -ea:com.wombat.fruitbat... -da:com.wombat.fruitbat.Brickbat MyClass</p> <dl> 
<dt>-enablesystemassertions or -esa</dt> 
<dd>Enables assertions in all system classes.</dd> 
<dt>-help, -h, or -?</dt> 
<dd>Prints the help message to the error stream.</dd> 
<dt>--help</dt> 
<dd>Prints the help message to the output stream.</dd> 
<dt>-javaagent:<i>jarpath</i>[=<i>options</i>]</dt> 
<dd>Loads the specified Java programming language agent. See java.lang.instrument.</dd> 
<dt>--show-version</dt> 
<dd>Prints the product version to the output stream and continues.</dd> 
<dt>-showversion</dt> 
<dd>Prints the product version to the error stream and continues.</dd> 
<dt>--show-module-resolution</dt> 
<dd>Shows module resolution output during startup.</dd> 
<dt>-splash:<i>imagepath</i></dt> 
<dd>Shows the splash screen with the image specified by <i>imagepath</i>. HiDPI scaled images are automatically supported and used if available. The unscaled image file name, such as image.ext, should always be passed as the argument to the -splash option. The most appropriate scaled image provided is picked up automatically.</dd>
</dl>
<p>For example, to show the splash.gif file from the images directory when starting your application, use the following option:</p>
<p>-splash:images/splash.gif</p>
<p>See the SplashScreen API documentation for more information.</p>
<dl> 
<dt>-verbose:class</dt> 
<dd>Displays information about each loaded class.</dd> 
<dt>-verbose:gc</dt> 
<dd>Displays information about each garbage collection (GC) event.</dd> 
<dt>-verbose:jni</dt> 
<dd>Displays information about the use of native methods and other Java Native Interface (JNI) activity.</dd> 
<dt>-verbose:module</dt> 
<dd>Displays information about the modules in use.</dd> 
<dt>--version</dt> 
<dd>Prints product version to the output stream and exits.</dd> 
<dt>-version</dt> 
<dd>Prints product version to the error stream and exits.</dd> 
<dt>-X</dt> 
<dd>Prints the help on extra options to the error stream.</dd> 
<dt>--help-extra</dt> 
<dd>Prints the help on extra options to the output stream.</dd> 
<dt>@<i>argfile</i></dt> 
<dd>Specifies one or more argument files prefixed by @ used by the java command. It isn't uncommon for the java command line to be very long because of the .jar files needed in the classpath. The @<i>argfile</i> option overcomes command-line length limitations by enabling the launcher to expand the contents of argument files after shell expansion, but before argument processing. Contents in the argument files are expanded because otherwise, they would be specified on the command line until the --disable-@files option was encountered.</dd>
</dl>
<p>The argument files can also contain the main class name and all options. If an argument file contains all of the options required by the java command, then the command line could simply be:</p>
<p>java @<i>argfile</i></p>
<p>See <b>java Command-Line Argument Files</b> for a description and examples of using @-argfiles.</p> <h2>EXTRA OPTIONS FOR JAVA</h2>
<p>The following java options are general purpose options that are specific to the Java HotSpot Virtual Machine.</p>
<dl> 
<dt>-Xbatch</dt> 
<dd>Disables background compilation. By default, the JVM compiles the method as a background task, running the method in interpreter mode until the background compilation is finished. The -Xbatch flag disables background compilation so that compilation of all methods proceeds as a foreground task until completed. This option is equivalent to -XX:-BackgroundCompilation.</dd> 
<dt>-Xbootclasspath/a:<i>directories</i>|<i>zip</i>|<i>JAR-files</i></dt> 
<dd>Specifies a list of directories, JAR files, and ZIP archives to append to the end of the default bootstrap class path.</dd>
</dl>
<p>On Windows, semicolons (;) separate entities in this list; on other platforms it is a colon (:).</p>
<dl> 
<dt>-Xcheck:jni</dt> 
<dd>Performs additional checks for Java Native Interface (JNI) functions.</dd>
</dl>
<p>The following checks are considered indicative of significant problems with the native code, and the JVM terminates with an irrecoverable error in such cases:</p><ul> <li>The thread doing the call is not attached to the JVM.</li> <li>The thread doing the call is using the JNIEnv belonging to another thread.</li> <li>A parameter validation check fails:</li>
</ul> <dl> 
<dt>•</dt> 
<dd>A jfieldID, or jmethodID, is detected as being invalid. For example:</dd>
</dl> <ul> <li>Of the wrong type</li> <li>Associated with the wrong class</li>
</ul> <ul> <li>A parameter of the wrong type is detected.</li> <li>An invalid parameter value is detected. For example:</li>
</ul> <ul> <li>NULL where not permitted</li> <li>An out-of-bounds array index, or frame capacity</li> <li>A non-UTF-8 string</li> <li>An invalid JNI reference</li> <li>An attempt to use a ReleaseXXX function on a parameter not produced by the corresponding GetXXX function</li>
</ul> <p>The following checks only result in warnings being printed:</p><ul> <li>A JNI call was made without checking for a pending exception from a previous JNI call, and the current call is not safe when an exception may be pending.</li> <li>A class descriptor is in decorated format (Lname;) when it should not be.</li> <li>A NULL parameter is allowed, but its use is questionable.</li> <li>Calling other JNI functions in the scope of Get/ReleasePrimitiveArrayCritical or Get/ReleaseStringCritical Expect a performance degradation when this option is used.</li>
</ul> <dl> 
<dt>-Xcomp</dt> 
<dd>Testing mode to exercise JIT compilers. This option should not be used in production environments.</dd> 
<dt>-Xdebug</dt> 
<dd>Does nothing; deprecated for removal in a future release.</dd> 
<dt>-Xdiag</dt> 
<dd>Shows additional diagnostic messages.</dd> 
<dt>-Xint</dt> 
<dd>Runs the application in interpreted-only mode. Compilation to native code is disabled, and all bytecode is executed by the interpreter. The performance benefits offered by the just-in-time (JIT) compiler aren't present in this mode.</dd> 
<dt>-Xinternalversion</dt> 
<dd>Displays more detailed JVM version information than the -version option, and then exits.</dd> 
<dt>-Xlog:<i>option</i></dt> 
<dd>Configure or enable logging with the Java Virtual Machine (JVM) unified logging framework. See <b>Enable Logging with the JVM Unified Logging Framework</b>.</dd> 
<dt>-Xmixed</dt> 
<dd>Executes all bytecode by the interpreter except for hot methods, which are compiled to native code. On by default. Use -Xint to switch off.</dd> 
<dt>-Xmn <i>size</i></dt> 
<dd>Sets the initial and maximum size (in bytes) of the heap for the young generation (nursery) in the generational collectors. Append the letter k or K to indicate kilobytes, m or M to indicate megabytes, or g or G to indicate gigabytes. The young generation region of the heap is used for new objects. GC is performed in this region more often than in other regions. If the size for the young generation is too small, then a lot of minor garbage collections are performed. If the size is too large, then only full garbage collections are performed, which can take a long time to complete. It is recommended that you do not set the size for the young generation for the G1 collector, and keep the size for the young generation greater than 25% and less than 50% of the overall heap size for other collectors. The following examples show how to set the initial and maximum size of young generation to 256 MB using various units:</dd>
<dd> <pre>-Xmn256m
-Xmn262144k
-Xmn268435456
    </pre> Instead of the -Xmn option to set both the initial and maximum size of the heap for the young generation, you can use -XX:NewSize to set the initial size and -XX:MaxNewSize to set the maximum size.</dd></dl> <dl> 
<dt>-Xms <i>size</i></dt> 
<dd>Sets the minimum and the initial size (in bytes) of the heap. This value must be a multiple of 1024 and greater than 1 MB. Append the letter k or K to indicate kilobytes, m or M to indicate megabytes, or g or G to indicate gigabytes. The following examples show how to set the size of allocated memory to 6 MB using various units:</dd>
<dd> <pre>-Xms6291456
-Xms6144k
-Xms6m
    </pre> If you do not set this option, then the initial size will be set as the sum of the sizes allocated for the old generation and the young generation. The initial size of the heap for the young generation can be set using the -Xmn option or the -XX:NewSize option. Note that the -XX:InitialHeapSize option can also be used to set the initial heap size. If it appears after -Xms on the command line, then the initial heap size gets set to the value specified with -XX:InitialHeapSize.</dd></dl> <dl> 
<dt>-Xmx <i>size</i></dt> 
<dd>Specifies the maximum size (in bytes) of the heap. This value must be a multiple of 1024 and greater than 2 MB. Append the letter k or K to indicate kilobytes, m or M to indicate megabytes, or g or G to indicate gigabytes. The default value is chosen at runtime based on system configuration. For server deployments, -Xms and -Xmx are often set to the same value. The following examples show how to set the maximum allowed size of allocated memory to 80 MB using various units:</dd>
<dd> <pre>-Xmx83886080
-Xmx81920k
-Xmx80m
    </pre> The -Xmx option is equivalent to -XX:MaxHeapSize.</dd></dl> <dl> 
<dt>-Xnoclassgc</dt> 
<dd>Disables garbage collection (GC) of classes. This can save some GC time, which shortens interruptions during the application run. When you specify -Xnoclassgc at startup, the class objects in the application are left untouched during GC and are always be considered live. This can result in more memory being permanently occupied which, if not used carefully, throws an out-of-memory exception.</dd> 
<dt>-Xrs</dt> 
<dd>Reduces the use of operating system signals by the JVM. Shutdown hooks enable the orderly shutdown of a Java application by running user cleanup code (such as closing database connections) at shutdown, even if the JVM terminates abruptly.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>Non-Windows:</b></dd>
</dl> <ul> <li>The JVM catches signals to implement shutdown hooks for unexpected termination. The JVM uses SIGHUP, SIGINT, and SIGTERM to initiate the running of shutdown hooks.</li> <li>Applications embedding the JVM frequently need to trap signals such as SIGINT or SIGTERM, which can lead to interference with the JVM signal handlers. The -Xrs option is available to address this issue. When -Xrs is used, the signal masks for SIGINT, SIGTERM, SIGHUP, and SIGQUIT aren't changed by the JVM, and signal handlers for these signals aren't installed.</li>
</ul> <dl> 
<dt>•</dt> 
<dd><b>Windows:</b></dd>
</dl> <ul> <li>The JVM watches for console control events to implement shutdown hooks for unexpected termination. Specifically, the JVM registers a console control handler that begins shutdown-hook processing and returns TRUE for CTRL_C_EVENT, CTRL_CLOSE_EVENT, CTRL_LOGOFF_EVENT, and CTRL_SHUTDOWN_EVENT.</li> <li>The JVM uses a similar mechanism to implement the feature of dumping thread stacks for debugging purposes. The JVM uses CTRL_BREAK_EVENT to perform thread dumps.</li> <li>If the JVM is run as a service (for example, as a servlet engine for a web server), then it can receive CTRL_LOGOFF_EVENT but shouldn't initiate shutdown because the operating system doesn't actually terminate the process. To avoid possible interference such as this, the -Xrs option can be used. When the -Xrs option is used, the JVM doesn't install a console control handler, implying that it doesn't watch for or process CTRL_C_EVENT, CTRL_CLOSE_EVENT, CTRL_LOGOFF_EVENT, or CTRL_SHUTDOWN_EVENT.</li>
</ul>
<p>There are two consequences of specifying -Xrs:</p><ul> <li><b>Non-Windows:</b> SIGQUIT thread dumps aren't available.</li> <li><b>Windows:</b> Ctrl + Break thread dumps aren't available. User code is responsible for causing shutdown hooks to run, for example, by calling System.exit() when the JVM is to be terminated.</li>
</ul> <dl> 
<dt>-Xshare:<i>mode</i></dt> 
<dd>Sets the class data sharing (CDS) mode.</dd>
</dl>
<p>Possible <i>mode</i> arguments for this option include the following:</p><dl> 
<dt>auto</dt> 
<dd>Use shared class data if possible (default).</dd> 
<dt>on</dt> 
<dd>Require using shared class data, otherwise fail.</dd>
</dl> <p><b>Note:</b> The -Xshare:on option is used for testing purposes only. It may cause the VM to unexpectedly exit during start-up when the CDS archive cannot be used (for example, when certain VM parameters are changed, or when a different JDK is used). This option should not be used in production environments.</p> <dl> 
<dt>off</dt> 
<dd>Do not attempt to use shared class data.</dd>
</dl> <dl> 
<dt>-XshowSettings</dt> 
<dd>Shows all settings and then continues.</dd> 
<dt>-XshowSettings:<i>category</i></dt> 
<dd>Shows settings and continues. Possible <i>category</i> arguments for this option include the following:</dd>
</dl> <dl> 
<dt>all</dt> 
<dd>Shows all categories of settings in <b>verbose</b> detail.</dd> 
<dt>locale</dt> 
<dd>Shows settings related to locale.</dd> 
<dt>properties</dt> 
<dd>Shows settings related to system properties.</dd> 
<dt>security</dt> 
<dd>Shows all settings related to security.</dd>
</dl>
<p>sub-category arguments for security include the following:</p><ul> <li>security:all : shows all security settings</li> <li>security:properties : shows security properties</li> <li>security:providers : shows static security provider settings</li> <li>security:tls : shows TLS related security settings</li>
</ul> <dl> 
<dt>vm</dt> 
<dd>Shows the settings of the JVM.</dd> 
<dt>system</dt> 
<dd><b>Linux only:</b> Shows host system or container configuration and continues.</dd>
</dl> <dl> 
<dt>-Xss <i>size</i></dt> 
<dd>Sets the thread stack size (in bytes). Append the letter k or K to indicate KB, m or M to indicate MB, or g or G to indicate GB. The actual size may be rounded up to a multiple of the system page size as required by the operating system. The default value depends on the platform. For example:</dd>
</dl> <ul> <li>Linux/x64: 1024 KB</li> <li>Linux/Aarch64: 2048 KB</li> <li>macOS/x64: 1024 KB</li> <li>macOS/Aarch64: 2048 KB</li> <li>Windows: The default value depends on virtual memory The following examples set the thread stack size to 1024 KB in different units:</li>
</ul>
<dl> 
 
<dd> <pre>-Xss1m
-Xss1024k
-Xss1048576
    </pre> This option is similar to -XX:ThreadStackSize.</dd>
</dl> <dl> 
<dt>--add-reads <i>module</i>=<i>target-module</i>(,<i>target-module</i>)*</dt> 
<dd>Updates <i>module</i> to read the <i>target-module</i>, regardless of the module declaration. <i>target-module</i> can be ALL-UNNAMED to read all unnamed modules.</dd> 
<dt>--add-exports <i>module</i>/<i>package</i>=<i>target-module</i>(,<i>target-module</i>)*</dt> 
<dd>Updates <i>module</i> to export <i>package</i> to <i>target-module</i>, regardless of module declaration. <i>target-module</i> can be ALL-UNNAMED to export to all unnamed modules.</dd> 
<dt>--add-opens <i>module</i>/<i>package</i>=<i>target-module</i>(,<i>target-module</i>)*</dt> 
<dd>Updates <i>module</i> to open <i>package</i> to <i>target-module</i>, regardless of module declaration.</dd> 
<dt>--limit-modules <i>module</i>[,<i>module</i>...]</dt> 
<dd>Specifies the limit of the universe of observable modules.</dd> 
<dt>--patch-module <i>module</i>=<i>file</i>(;<i>file</i>)*</dt> 
<dd>Overrides or augments a module with classes and resources in JAR files or directories.</dd> 
<dt>--source <i>version</i></dt> 
<dd>Sets the version of the source in source-file mode.</dd> 
<dt>--sun-misc-unsafe-memory-access= <i>value</i></dt> 
<dd>Allow or deny usage of unsupported API sun.misc.Unsafe. <i>value</i> is one of:</dd>
</dl> <dl> 
<dt>allow</dt> 
<dd>Allow use of the memory-access methods with no warnings at run time.</dd> 
<dt>warn</dt> 
<dd>Allow use of the memory-access methods, but issues a warning on the first occasion that any memory-access method is used. At most one warning is issued.</dd> 
<dt>debug</dt> 
<dd>Allow use of the memory-access methods, but issue a one-line warning and a stack trace when any memory-access method is used.</dd> 
<dt>deny</dt> 
<dd>Disallow use of the memory-access methods by throwing an UnsupportedOperationException on every usage. The default value when the option is not specified is warn.</dd>
</dl> <h2>EXTRA OPTIONS FOR MACOS</h2>
<p>The following extra options are macOS specific.</p>
<dl> 
<dt>-XstartOnFirstThread</dt> 
<dd>Runs the main() method on the first (AppKit) thread.</dd> 
<dt>-Xdock:name=<i>application_name</i></dt> 
<dd>Overrides the default application name displayed in dock.</dd> 
<dt>-Xdock:icon=<i>path_to_icon_file</i></dt> 
<dd>Overrides the default icon displayed in dock.</dd>
</dl> <h2>ADVANCED OPTIONS FOR JAVA</h2>
<p>These java options can be used to enable other advanced options.</p>
<dl> 
<dt>-XX:+UnlockDiagnosticVMOptions</dt> 
<dd>Unlocks the options intended for diagnosing the JVM. By default, this option is disabled and diagnostic options aren't available.</dd>
</dl>
<p>Command line options that are enabled with the use of this option are not supported. If you encounter issues while using any of these options, it is very likely that you will be required to reproduce the problem without using any of these unsupported options before Oracle Support can assist with an investigation. It is also possible that any of these options may be removed or their behavior changed without any warning.</p>
<dl> 
<dt>-XX:+UnlockExperimentalVMOptions</dt> 
<dd>Unlocks the options that provide experimental features in the JVM. By default, this option is disabled and experimental features aren't available.</dd>
</dl> <h2>ADVANCED RUNTIME OPTIONS FOR JAVA</h2>
<p>These java options control the runtime behavior of the Java HotSpot VM.</p>
<dl> 
<dt>-XX:ActiveProcessorCount=<i>x</i></dt> 
<dd>Overrides the number of CPUs that the VM will use to calculate the size of thread pools it will use for various operations such as Garbage Collection and ForkJoinPool.</dd>
</dl>
<p>The VM normally determines the number of available processors from the operating system. This flag can be useful for partitioning CPU resources when running multiple Java processes in docker containers. This flag is honored even if UseContainerSupport is not enabled. See -XX:-UseContainerSupport for a description of enabling and disabling container support.</p>
<dl> 
<dt>-XX:AllocateHeapAt=<i>path</i></dt> 
<dd>Takes a path to the file system and uses memory mapping to allocate the object heap on the memory device. Using this option enables the HotSpot VM to allocate the Java object heap on an alternative memory device, such as an NV-DIMM, specified by the user.</dd>
</dl>
<p>Alternative memory devices that have the same semantics as DRAM, including the semantics of atomic operations, can be used instead of DRAM for the object heap without changing the existing application code. All other memory structures (such as the code heap, metaspace, and thread stacks) continue to reside in DRAM. Some operating systems expose non-DRAM memory through the file system. Memory-mapped files in these file systems bypass the page cache and provide a direct mapping of virtual memory to the physical memory on the device. The existing heap related flags (such as -Xmx and -Xms) and garbage-collection related flags continue to work as before.</p>
<dl> 
<dt>-XX:-CompactStrings</dt> 
<dd>Disables the Compact Strings feature. By default, this option is enabled. When this option is enabled, Java Strings containing only single-byte characters are internally represented and stored as single-byte-per-character Strings using ISO-8859-1 / Latin-1 encoding. This reduces, by 50%, the amount of space required for Strings containing only single-byte characters. For Java Strings containing at least one multibyte character: these are represented and stored as 2 bytes per character using UTF-16 encoding. Disabling the Compact Strings feature forces the use of UTF-16 encoding as the internal representation for all Java Strings.</dd>
</dl>
<p>Cases where it may be beneficial to disable Compact Strings include the following:</p><ul> <li>When it's known that an application overwhelmingly will be allocating multibyte character Strings</li> <li>In the unexpected event where a performance regression is observed in migrating from Java SE 8 to Java SE 9 and an analysis shows that Compact Strings introduces the regression In both of these scenarios, disabling Compact Strings makes sense.</li>
</ul> <dl> 
<dt>-XX:ErrorFile=<i>filename</i></dt> 
<dd>Specifies the path and file name to which error data is written when an irrecoverable error occurs. By default, this file is created in the current working directory and named hs_err_pid<i>pid</i>.log where <i>pid</i> is the identifier of the process that encountered the error.</dd>
</dl>
<p>The following example shows how to set the default log file (note that the identifier of the process is specified as %p):</p>
<p>-XX:ErrorFile=./hs_err_pid%p.log</p> <dl> 
<dt>•</dt> 
<dd><b>Non-Windows:</b> The following example shows how to set the error log to /var/log/java/java_error.log:</dd>
</dl> <p>-XX:ErrorFile=/var/log/java/java_error.log</p> <dl> 
<dt>•</dt> 
<dd><b>Windows:</b> The following example shows how to set the error log file to C:/log/java/java_error.log:</dd>
</dl> <p>-XX:ErrorFile=C:/log/java/java_error.log</p> <p>If the file exists, and is writeable, then it will be overwritten. Otherwise, if the file can't be created in the specified directory (due to insufficient space, permission problem, or another issue), then the file is created in the temporary directory for the operating system:</p><ul> <li><b>Non-Windows:</b> The temporary directory is /tmp.</li> <li><b>Windows:</b> The temporary directory is specified by the value of the TMP environment variable; if that environment variable isn't defined, then the value of the TEMP environment variable is used.</li>
</ul> <dl> 
<dt>-XX:+ExtensiveErrorReports</dt> 
<dd>Enables the reporting of more extensive error information in the ErrorFile. This option can be turned on in environments where maximal information is desired - even if the resulting logs may be quite large and/or contain information that might be considered sensitive. The information can vary from release to release, and across different platforms. By default this option is disabled.</dd> 
<dt>-XX:FlightRecorderOptions=<i>parameter</i>=<i>value</i> (or) -XX:FlightRecorderOptions:<i>parameter</i>=<i>value</i></dt> 
<dd>Sets the parameters that control the behavior of JFR. Multiple parameters can be specified by separating them with a comma.</dd>
</dl>
<p>The following list contains the available JFR <i>parameter</i>=<i>value</i> entries:</p><dl> 
<dt>globalbuffersize=<i>size</i></dt> 
<dd>Specifies the total amount of primary memory used for data retention. The default value is based on the value specified for memorysize. Change the memorysize parameter to alter the size of global buffers.</dd> 
<dt>maxchunksize=<i>size</i></dt> 
<dd>Specifies the maximum size (in bytes) of the data chunks in a recording. Append m or M to specify the size in megabytes (MB), or g or G to specify the size in gigabytes (GB). By default, the maximum size of data chunks is set to 12 MB. The minimum allowed is 1 MB.</dd> 
<dt>memorysize=<i>size</i></dt> 
<dd>Determines how much buffer memory should be used, and sets the globalbuffersize and numglobalbuffers parameters based on the size specified. Append m or M to specify the size in megabytes (MB), or g or G to specify the size in gigabytes (GB). By default, the memory size is set to 10 MB.</dd> 
<dt>numglobalbuffers</dt> 
<dd>Specifies the number of global buffers used. The default value is based on the memory size specified. Change the memorysize parameter to alter the number of global buffers.</dd> 
<dt>old-object-queue-size=number-of-objects</dt> 
<dd>Maximum number of old objects to track. By default, the number of objects is set to 256.</dd> 
<dt>preserve-repository={true|false}</dt> 
<dd>Specifies whether files stored in the disk repository should be kept after the JVM has exited. If false, files are deleted. By default, this parameter is disabled.</dd> 
<dt>repository=<i>path</i></dt> 
<dd>Specifies the repository (a directory) for temporary disk storage. By default, the system's temporary directory is used.</dd> 
<dt>retransform={true|false}</dt> 
<dd>Specifies whether event classes should be retransformed using JVMTI. If false, instrumentation is added when event classes are loaded. By default, this parameter is enabled.</dd> 
<dt>stackdepth=<i>depth</i></dt> 
<dd>Stack depth for stack traces. By default, the depth is set to 64 method calls. The maximum is 2048. Values greater than 64 could create significant overhead and reduce performance.</dd> 
<dt>threadbuffersize=<i>size</i></dt> 
<dd>Specifies the per-thread local buffer size (in bytes). By default, the local buffer size is set to 8 kilobytes, with a minimum value of 4 kilobytes. Overriding this parameter could reduce performance and is not recommended.</dd>
</dl> <dl> 
<dt>-XX:LargePageSizeInBytes=<i>size</i></dt> 
<dd>Sets the maximum large page size (in bytes) used by the JVM. The <i>size</i> argument must be a valid page size supported by the environment to have any effect. Append the letter k or K to indicate kilobytes, m or M to indicate megabytes, or g or G to indicate gigabytes. By default, the size is set to 0, meaning that the JVM will use the default large page size for the environment as the maximum size for large pages. See <b>Large Pages</b>.</dd>
</dl>
<p>The following example describes how to set the large page size to 1 gigabyte (GB):</p>
<p>-XX:LargePageSizeInBytes=1g</p> <dl> 
<dt>-XX:MaxDirectMemorySize=<i>size</i></dt> 
<dd>Sets the maximum total size (in bytes) of the java.nio package, direct-buffer allocations. Append the letter k or K to indicate kilobytes, m or M to indicate megabytes, or g or G to indicate gigabytes. If not set, the flag is ignored and the JVM chooses the size for NIO direct-buffer allocations automatically.</dd>
</dl>
<p>The following examples illustrate how to set the NIO size to 1024 KB in different units:</p><dl> 
 
<dd> <pre>-XX:MaxDirectMemorySize=1m
-XX:MaxDirectMemorySize=1024k
-XX:MaxDirectMemorySize=1048576
    </pre> </dd>
</dl> <dl> 
<dt>-XX:-MaxFDLimit</dt> 
<dd>Disables the attempt to set the soft limit for the number of open file descriptors to the hard limit. By default, this option is enabled on all platforms, but is ignored on Windows. The only time that you may need to disable this is on macOS, where its use imposes a maximum of 10240, which is lower than the actual system maximum.</dd> 
<dt>-XX:NativeMemoryTracking=<i>mode</i></dt> 
<dd>Specifies the mode for tracking JVM native memory usage. Possible <i>mode</i> arguments for this option include the following:</dd>
</dl> <dl> 
<dt>off</dt> 
<dd>Instructs not to track JVM native memory usage. This is the default behavior if you don't specify the -XX:NativeMemoryTracking option.</dd> 
<dt>summary</dt> 
<dd>Tracks memory usage only by JVM subsystems, such as Java heap, class, code, and thread.</dd> 
<dt>detail</dt> 
<dd>In addition to tracking memory usage by JVM subsystems, track memory usage by individual CallSite, individual virtual memory region and its committed regions.</dd>
</dl> <dl> 
<dt>-XX:TrimNativeHeapInterval=<i>millis</i></dt> 
<dd>Interval, in ms, at which the JVM will trim the native heap. Lower values will reclaim memory more eagerly at the cost of higher overhead. A value of 0 (default) disables native heap trimming. Native heap trimming is performed in a dedicated thread.</dd>
</dl>
<p>This option is only supported on Linux with GNU C Library (glibc).</p>
<dl> 
<dt>-XX:+NeverActAsServerClassMachine</dt> 
<dd>Enable the &quot;Client VM emulation&quot; mode which only uses the C1 JIT compiler, a 32Mb CodeCache and the Serial GC. The maximum amount of memory that the JVM may use (controlled by the -XX:MaxRAM=n flag) is set to 1GB by default. The string &quot;emulated-client&quot; is added to the JVM version string.</dd>
</dl>
<p>By default the flag is set to true only on Windows in 32-bit mode and false in all other cases. The &quot;Client VM emulation&quot; mode will not be enabled if any of the following flags are used on the command line:</p><dl> 
 
<dd> <pre>-XX:{+|-}TieredCompilation
-XX:CompilationMode=mode
-XX:TieredStopAtLevel=n
-XX:{+|-}EnableJVMCI
-XX:{+|-}UseJVMCICompiler
    </pre> </dd>
</dl> <dl> 
<dt>-XX:ObjectAlignmentInBytes=<i>alignment</i></dt> 
<dd>Sets the memory alignment of Java objects (in bytes). By default, the value is set to 8 bytes. The specified value should be a power of 2, and must be within the range of 8 and 256 (inclusive). This option makes it possible to use compressed pointers with large Java heap sizes.</dd>
</dl>
<p>The heap size limit in bytes is calculated as:</p>
<p>4GB * ObjectAlignmentInBytes</p> <p><b>Note:</b> As the alignment value increases, the unused space between objects also increases. As a result, you may not realize any benefits from using compressed pointers with large Java heap sizes.</p> <dl> 
<dt>-XX:OnError=<i>string</i></dt> 
<dd>Sets a custom command or a series of semicolon-separated commands to run when an irrecoverable error occurs. If the string contains spaces, then it must be enclosed in quotation marks.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>Non-Windows:</b> The following example shows how the -XX:OnError option can be used to run the gcore command to create a core image, and start the gdb debugger to attach to the process in case of an irrecoverable error (the %p designates the current process identifier):</dd>
</dl> <p>-XX:OnError=&quot;gcore %p;gdb -p %p&quot;</p> <dl> 
<dt>•</dt> 
<dd><b>Windows:</b> The following example shows how the -XX:OnError option can be used to run the userdump.exe utility to obtain a crash dump in case of an irrecoverable error (the %p designates the current process identifier). This example assumes that the path to the userdump.exe utility is specified in the PATH environment variable:</dd>
</dl> <p>-XX:OnError=&quot;userdump.exe %p&quot;</p> <dl> 
<dt>-XX:OnOutOfMemoryError=<i>string</i></dt> 
<dd>Sets a custom command or a series of semicolon-separated commands to run when an OutOfMemoryError exception is first thrown by the JVM. If the string contains spaces, then it must be enclosed in quotation marks. For an example of a command string, see the description of the -XX:OnError option. This applies only to OutOfMemoryError exceptions caused by Java Heap exhaustion; it does not apply to OutOfMemoryError exceptions thrown directly from Java code, nor by the JVM for other types of resource exhaustion (such as native thread creation errors).</dd> 
<dt>-XX:+PrintCommandLineFlags</dt> 
<dd>Enables printing of ergonomically selected JVM flags that appeared on the command line. It can be useful to know the ergonomic values set by the JVM, such as the heap space size and the selected garbage collector. By default, this option is disabled and flags aren't printed.</dd> 
<dt>-XX:+PreserveFramePointer</dt> 
<dd>Selects between using the RBP register as a general purpose register (-XX:-PreserveFramePointer) and using the RBP register to hold the frame pointer of the currently executing method (-XX:+PreserveFramePointer). If the frame pointer is available, then external profiling tools (for example, Linux perf) can construct more accurate stack traces.</dd> 
<dt>-XX:+PrintNMTStatistics</dt> 
<dd>Enables printing of collected native memory tracking data at JVM exit when native memory tracking is enabled (see -XX:NativeMemoryTracking). By default, this option is disabled and native memory tracking data isn't printed.</dd> 
<dt>-XX:SharedArchiveFile=<i>path</i></dt> 
<dd>Specifies the path and name of the class data sharing (CDS) archive file</dd>
</dl>
<p>See <b>Application Class Data Sharing</b>.</p>
<dl> 
<dt>-XX:+VerifySharedSpaces</dt> 
<dd>If this option is specified, the JVM will load a CDS archive file only if it passes an integrity check based on CRC32 checksums. The purpose of this flag is to check for unintentional damage to CDS archive files in transmission or storage. To guarantee the security and proper operation of CDS, the user must ensure that the CDS archive files used by Java applications cannot be modified without proper authorization.</dd> 
<dt>-XX:SharedArchiveConfigFile=<i>shared_config_file</i></dt> 
<dd>Specifies additional shared data added to the archive file.</dd> 
<dt>-XX:SharedClassListFile=<i>file_name</i></dt> 
<dd>Specifies the text file that contains the names of the classes to store in the class data sharing (CDS) archive. This file contains the full name of one class per line, except slashes (/) replace dots (.). For example, to specify the classes java.lang.Object and hello.Main, create a text file that contains the following two lines:</dd>
<dd> <pre>java/lang/Object
hello/Main
    </pre> The classes that you specify in this text file should include the classes that are commonly used by the application. They may include any classes from the application, extension, or bootstrap class paths. See <b>Application Class Data Sharing</b>.</dd></dl> <dl> 
<dt>-XX:+ShowCodeDetailsInExceptionMessages</dt> 
<dd>Enables printing of improved NullPointerException messages. When an application throws a NullPointerException, the option enables the JVM to analyze the program's bytecode instructions to determine precisely which reference is null, and describes the source with a null-detail message. The null-detail message is calculated and returned by NullPointerException.getMessage(), and will be printed as the exception message along with the method, filename, and line number. By default, this option is enabled.</dd> 
<dt>-XX:+ShowMessageBoxOnError</dt> 
<dd>Enables the display of a dialog box when the JVM experiences an irrecoverable error. This prevents the JVM from exiting and keeps the process active so that you can attach a debugger to it to investigate the cause of the error. By default, this option is disabled.</dd> 
<dt>-XX:StartFlightRecording:<i>parameter</i>=<i>value</i></dt> 
<dd>Starts a JFR recording for the Java application. This option is equivalent to the JFR.start diagnostic command that starts a recording during runtime. -XX:StartFlightRecording:help prints available options and example command lines. You can set the following <i>parameter</i>=<i>value</i> entries when starting a JFR recording:</dd>
</dl> <dl> 
<dt>delay=<i>time</i></dt> 
<dd>Specifies the delay between the Java application launch time and the start of the recording. Append s to specify the time in seconds, m for minutes, h for hours, or d for days (for example, specifying 10m means 10 minutes). By default, there's no delay, and this parameter is set to 0.</dd> 
<dt>disk={true|false}</dt> 
<dd>Specifies whether to write data to disk while recording. By default, this parameter is enabled.</dd> 
<dt>dumponexit={true|false}</dt> 
<dd>Specifies if the running recording is dumped when the JVM shuts down. If enabled and a filename is not entered, the recording is written to a file in the directory where the process was started. The file name is a system-generated name that contains the process ID, recording ID, and current timestamp, similar to hotspot-pid-47496-id-1-2018_01_25_19_10_41.jfr. By default, this parameter is disabled.</dd> 
<dt>duration=<i>time</i></dt> 
<dd>Specifies the duration of the recording. Append s to specify the time in seconds, m for minutes, h for hours, or d for days (for example, specifying 5h means 5 hours). By default, the duration isn't limited, and this parameter is set to 0.</dd> 
<dt>filename=<i>path</i></dt> 
<dd>Specifies the path and name of the file to which the recording is written when the recording is stopped, for example:</dd>
</dl> <ul> <li>recording.jfr</li> <li>/home/user/recordings/recording.jfr</li> <li>c:\recordings\recording.jfr If %p and/or %t is specified in the filename, it expands to the JVM's PID and the current timestamp, respectively. The filename may also be a directory in which case, the filename is generated from the PID and the current date in the specified directory.</li>
</ul> <dl> 
<dt>name=<i>identifier</i></dt> 
<dd>Takes both the name and the identifier of a recording.</dd> 
<dt>maxage=<i>time</i></dt> 
<dd>Specifies the maximum age of disk data to keep for the recording. This parameter is valid only when the disk parameter is set to true. Append s to specify the time in seconds, m for minutes, h for hours, or d for days (for example, specifying 30s means 30 seconds). By default, the maximum age isn't limited, and this parameter is set to 0s.</dd> 
<dt>maxsize=<i>size</i></dt> 
<dd>Specifies the maximum size (in bytes) of disk data to keep for the recording. This parameter is valid only when the disk parameter is set to true. The value must not be less than the value for the maxchunksize parameter set with -XX:FlightRecorderOptions. Append m or M to specify the size in megabytes, or g or G to specify the size in gigabytes. By default, the maximum size of disk data isn't limited, and this parameter is set to 0.</dd> 
<dt>path-to-gc-roots={true|false}</dt> 
<dd>Specifies whether to collect the path to garbage collection (GC) roots at the end of a recording. By default, this parameter is disabled.</dd>
</dl>
<p>The path to GC roots is useful for finding memory leaks, but collecting it is time-consuming. Enable this option only when you start a recording for an application that you suspect has a memory leak. If the settings parameter is set to profile, the stack trace from where the potential leaking object was allocated is included in the information collected.</p>
<dl> 
<dt>report-on-exit=<i>identifier</i></dt> 
<dd>Specifies the name of the view to display when the Java Virtual Machine (JVM) shuts down. To specify more than one view, use the report-on-exit parameter repeatedly. This option is not available if the disk option is set to false. For a list of available views, see jfr help view. By default, no report is generated.</dd> 
<dt>settings=<i>path</i></dt> 
<dd>Specifies the path and name of the event settings file (of type JFC). By default, the default.jfc file is used, which is located in JAVA_HOME/lib/jfr. This default settings file collects a predefined set of information with low overhead, so it has minimal impact on performance and can be used with recordings that run continuously.</dd>
</dl>
<p>A second settings file is also provided, profile.jfc, which provides more data than the default configuration, but can have more overhead and impact performance. Use this configuration for short periods of time when more information is needed.</p><p>You can specify values for multiple parameters by separating them with a comma. Event settings and .jfc options can be specified using the following syntax:</p><dl> 
<dt>option=<i>value</i></dt> 
<dd>Specifies the option value to modify. To list available options, use the JAVA_HOME/bin/jfr tool.</dd> 
<dt>event-setting=<i>value</i></dt> 
<dd>Specifies the event setting value to modify. Use the form: &lt;event-name&gt;#&lt;setting-name&gt;=&lt;value&gt;. To add a new event setting, prefix the event name with '+'. You can specify values for multiple event settings and .jfc options by separating them with a comma. In case of a conflict between a parameter and a .jfc option, the parameter will take precedence. The whitespace delimiter can be omitted for timespan values, i.e. 20ms. For more information about the settings syntax, see Javadoc of the jdk.jfr package. To only see warnings and errors from JFR during startup set -Xlog:jfr+startup=warning.</dd>
</dl> <dl> 
<dt>-XX:ThreadStackSize=<i>size</i></dt> 
<dd>Sets the Java thread stack size (in kilobytes). Use of a scaling suffix, such as k, results in the scaling of the kilobytes value so that -XX:ThreadStackSize=1k sets the Java thread stack size to 1024*1024 bytes or 1 megabyte. The default value depends on the platform. For example:</dd>
</dl> <ul> <li>Linux/x64: 1024 KB</li> <li>Linux/Aarch64: 2048 KB</li> <li>macOS/x64: 1024 KB</li> <li>macOS/Aarch64: 2048 KB</li> <li>Windows: The default value depends on virtual memory The following examples show how to set the thread stack size to 1 megabyte in different units:</li>
</ul>
<dl> 
 
<dd> <pre>-XX:ThreadStackSize=1k
-XX:ThreadStackSize=1024
    </pre> This option is similar to -Xss.</dd>
</dl> <dl> 
<dt>-XX:+UseCompactObjectHeaders</dt> 
<dd>Enables compact object headers. By default, this option is disabled. Enabling this option reduces memory footprint in the Java heap by 4 bytes per object (on average) and often improves performance.</dd>
</dl>
<p>The feature remains disabled by default while it continues to be evaluated. In a future release it is expected to be enabled by default, and eventually will be the only mode of operation.</p>
<dl> 
<dt>-XX:-UseCompressedOops</dt> 
<dd>Disables the use of compressed pointers. By default, this option is enabled, and compressed pointers are used. This will automatically limit the maximum ergonomically determined Java heap size to the maximum amount of memory that can be covered by compressed pointers. By default this range is 32 GB.</dd>
</dl>
<p>With compressed oops enabled, object references are represented as 32-bit offsets instead of 64-bit pointers, which typically increases performance when running the application with Java heap sizes smaller than the compressed oops pointer range. This option works only for 64-bit JVMs. It's possible to use compressed pointers with Java heap sizes greater than 32 GB. See the -XX:ObjectAlignmentInBytes option.</p>
<dl> 
<dt>-XX:-UseContainerSupport</dt> 
<dd><b>Linux only:</b> The VM now provides automatic container detection support, which allows the VM to determine the amount of memory and number of processors that are available to a Java process running in docker containers. It uses this information to allocate system resources. The default for this flag is true, and container support is enabled by default. It can be disabled with -XX:-UseContainerSupport.</dd>
</dl>
<p>Unified Logging is available to help to diagnose issues related to this support. Use -Xlog:os+container=trace for maximum logging of container information. See <b>Enable Logging with the JVM Unified Logging Framework</b> for a description of using Unified Logging.</p>
<dl> 
<dt>-XX:+UseLargePages</dt> 
<dd>Enables the use of large page memory. By default, this option is disabled and large page memory isn't used.</dd>
</dl>
<p>See <b>Large Pages</b>.</p>
<dl> 
<dt>-XX:+UseTransparentHugePages</dt> 
<dd><b>Linux only:</b> Enables the use of large pages that can dynamically grow or shrink. This option is disabled by default. You may encounter performance problems with transparent huge pages as the OS moves other pages around to create huge pages; this option is made available for experimentation.</dd> 
<dt>-XX:+AllowUserSignalHandlers</dt> 
<dd><b>Non-Windows:</b> Enables installation of signal handlers by the application. By default, this option is disabled and the application isn't allowed to install signal handlers.</dd> 
<dt>-XX:VMOptionsFile=<i>filename</i></dt> 
<dd>Allows user to specify VM options in a file, for example, java -XX:VMOptionsFile=/var/my_vm_options HelloWorld.</dd> 
<dt>-XX:UseBranchProtection=<i>mode</i></dt> 
<dd><b>Linux AArch64 only:</b> Specifies the branch protection mode. All options other than none require the VM to have been built with branch protection enabled. In addition, for full protection, any native libraries provided by applications should be compiled with the same level of protection.</dd>
</dl>
<p>Possible <i>mode</i> arguments for this option include the following:</p><dl> 
<dt>none</dt> 
<dd>Do not use branch protection. This is the default value.</dd> 
<dt>standard</dt> 
<dd>Enables all branch protection modes available on the current platform.</dd> 
<dt>pac-ret</dt> 
<dd>Enables protection against ROP based attacks. (AArch64 8.3+ only)</dd>
</dl> <h2>ADVANCED JIT COMPILER OPTIONS FOR JAVA</h2>
<p>These java options control the dynamic just-in-time (JIT) compilation performed by the Java HotSpot VM.</p>
<dl> 
<dt>-XX:AllocateInstancePrefetchLines=<i>lines</i></dt> 
<dd>Sets the number of lines to prefetch ahead of the instance allocation pointer. By default, the number of lines to prefetch is set to 1:</dd>
</dl> <p>-XX:AllocateInstancePrefetchLines=1</p> <dl> 
<dt>-XX:AllocatePrefetchDistance=<i>size</i></dt> 
<dd>Sets the size (in bytes) of the prefetch distance for object allocation. Memory about to be written with the value of new objects is prefetched up to this distance starting from the address of the last allocated object. Each Java thread has its own allocation point.</dd>
</dl>
<p>Negative values denote that prefetch distance is chosen based on the platform. Positive values are bytes to prefetch. Append the letter k or K to indicate kilobytes, m or M to indicate megabytes, or g or G to indicate gigabytes. The default value is set to -1. The following example shows how to set the prefetch distance to 1024 bytes:</p>
<p>-XX:AllocatePrefetchDistance=1024</p> <dl> 
<dt>-XX:AllocatePrefetchInstr=<i>instruction</i></dt> 
<dd>Sets the prefetch instruction to prefetch ahead of the allocation pointer. Possible values are from 0 to 3. The actual instructions behind the values depend on the platform. By default, the prefetch instruction is set to 0:</dd>
</dl> <p>-XX:AllocatePrefetchInstr=0</p> <dl> 
<dt>-XX:AllocatePrefetchLines=<i>lines</i></dt> 
<dd>Sets the number of cache lines to load after the last object allocation by using the prefetch instructions generated in compiled code. The default value is 1 if the last allocated object was an instance, and 3 if it was an array.</dd>
</dl>
<p>The following example shows how to set the number of loaded cache lines to 5:</p>
<p>-XX:AllocatePrefetchLines=5</p> <dl> 
<dt>-XX:AllocatePrefetchStepSize=<i>size</i></dt> 
<dd>Sets the step size (in bytes) for sequential prefetch instructions. Append the letter k or K to indicate kilobytes, m or M to indicate megabytes, g or G to indicate gigabytes. By default, the step size is set to 16 bytes:</dd>
</dl> <p>-XX:AllocatePrefetchStepSize=16</p> <dl> 
<dt>-XX:AllocatePrefetchStyle=<i>style</i></dt> 
<dd>Sets the generated code style for prefetch instructions. The <i>style</i> argument is an integer from 0 to 3:</dd>
</dl> <dl> 
<dt>0</dt> 
<dd>Don't generate prefetch instructions.</dd> 
<dt>1</dt> 
<dd>Execute prefetch instructions after each allocation. This is the default setting.</dd> 
<dt>2</dt> 
<dd>Use the thread-local allocation block (TLAB) watermark pointer to determine when prefetch instructions are executed.</dd> 
<dt>3</dt> 
<dd>Generate one prefetch instruction per cache line.</dd>
</dl> <dl> 
<dt>-XX:+BackgroundCompilation</dt> 
<dd>Enables background compilation. This option is enabled by default. To disable background compilation, specify -XX:-BackgroundCompilation (this is equivalent to specifying -Xbatch).</dd> 
<dt>-XX:CICompilerCount=<i>threads</i></dt> 
<dd>Sets the number of compiler threads to use for compilation. By default, the number of compiler threads is selected automatically depending on the number of CPUs and memory available for compiled code. The following example shows how to set the number of threads to 2:</dd>
</dl> <p>-XX:CICompilerCount=2</p> <dl> 
<dt>-XX:+UseDynamicNumberOfCompilerThreads</dt> 
<dd>Dynamically create compiler thread up to the limit specified by -XX:CICompilerCount. This option is enabled by default.</dd> 
<dt>-XX:CompileCommand=<i>command</i>,<i>method</i>[,<i>option</i>]</dt> 
<dd>Specifies a <i>command</i> to perform on a <i>method</i>. For example, to exclude the indexOf() method of the String class from being compiled, use the following:</dd>
</dl> <p>-XX:CompileCommand=exclude,java/lang/String.indexOf</p>
<p>Note that the full class name is specified, including all packages and subpackages separated by a slash (/). For easier cut-and-paste operations, it's also possible to use the method name format produced by the -XX:+PrintCompilation and -XX:+LogCompilation options:</p>
<p>-XX:CompileCommand=exclude,java.lang.String::indexOf</p>
<p>If the method is specified without the signature, then the command is applied to all methods with the specified name. However, you can also specify the signature of the method in the class file format. In this case, you should enclose the arguments in quotation marks, because otherwise the shell treats the semicolon as a command end. For example, if you want to exclude only the indexOf(String) method of the String class from being compiled, use the following:</p>
<p>-XX:CompileCommand=&quot;exclude,java/lang/String.indexOf,(Ljava/lang/String;)I&quot;</p>
<p>You can also use the asterisk (*) as a wildcard for class and method names. For example, to exclude all indexOf() methods in all classes from being compiled, use the following:</p>
<p>-XX:CompileCommand=exclude,*.indexOf</p>
<p>The commas and periods are aliases for spaces, making it easier to pass compiler commands through a shell. You can pass arguments to -XX:CompileCommand using spaces as separators by enclosing the argument in quotation marks:</p>
<p>-XX:CompileCommand=&quot;exclude java/lang/String indexOf&quot;</p>
<p>Note that after parsing the commands passed on the command line using the -XX:CompileCommand options, the JIT compiler then reads commands from the .hotspot_compiler file. You can add commands to this file or specify a different file using the -XX:CompileCommandFile option. To add several commands, either specify the -XX:CompileCommand option multiple times, or separate each argument with the new line separator (\n). The following commands are available:</p><dl> 
<dt>break</dt> 
<dd>Sets a breakpoint when debugging the JVM to stop at the beginning of compilation of the specified method.</dd> 
<dt>compileonly</dt> 
<dd>Excludes all methods from compilation except for the specified method. As an alternative, you can use the -XX:CompileOnly option, which lets you specify several methods.</dd> 
<dt>dontinline</dt> 
<dd>Prevents inlining of the specified method.</dd> 
<dt>exclude</dt> 
<dd>Excludes the specified method from compilation.</dd> 
<dt>help</dt> 
<dd>Prints a help message for the -XX:CompileCommand option.</dd> 
<dt>inline</dt> 
<dd>Attempts to inline the specified method.</dd> 
<dt>log</dt> 
<dd>Excludes compilation logging (with the -XX:+LogCompilation option) for all methods except for the specified method. By default, logging is performed for all compiled methods.</dd> 
<dt>option</dt> 
<dd>Passes a JIT compilation option to the specified method in place of the last argument (option). The compilation option is set at the end, after the method name. For example, to enable the BlockLayoutByFrequency option for the append() method of the StringBuffer class, use the following:</dd>
</dl> <p>-XX:CompileCommand=option,java/lang/StringBuffer.append,BlockLayoutByFrequency</p>
<p>You can specify multiple compilation options, separated by commas or spaces.</p>
<dl> 
<dt>print</dt> 
<dd>Prints generated assembler code after compilation of the specified method.</dd> 
<dt>quiet</dt> 
<dd>Instructs not to print the compile commands. By default, the commands that you specify with the -XX:CompileCommand option are printed; for example, if you exclude from compilation the indexOf() method of the String class, then the following is printed to standard output:</dd>
</dl> <p>CompilerOracle: exclude java/lang/String.indexOf</p>
<p>You can suppress this by specifying the -XX:CompileCommand=quiet option before other -XX:CompileCommand options.</p> <dl> 
<dt>-XX:CompileCommandFile=<i>filename</i></dt> 
<dd>Sets the file from which JIT compiler commands are read. By default, the .hotspot_compiler file is used to store commands performed by the JIT compiler.</dd>
</dl>
<p>Each line in the command file represents a command, a class name, and a method name for which the command is used. For example, this line prints assembly code for the toString() method of the String class:</p>
<p>print java/lang/String toString</p>
<p>If you're using commands for the JIT compiler to perform on methods, then see the -XX:CompileCommand option.</p>
<dl> 
<dt>-XX:CompilerDirectivesFile=<i>file</i></dt> 
<dd>Adds directives from a file to the directives stack when a program starts. See <b>Compiler Control</b> [https://docs.oracle.com/en/java/javase/12/vm/compiler-control1.html#GUID-94AD8194-786A-4F19-BFFF-278F8E237F3A].</dd>
</dl>
<p>The -XX:CompilerDirectivesFile option has to be used together with the -XX:UnlockDiagnosticVMOptions option that unlocks diagnostic JVM options.</p>
<dl> 
<dt>-XX:+CompilerDirectivesPrint</dt> 
<dd>Prints the directives stack when the program starts or when a new directive is added.</dd>
</dl>
<p>The -XX:+CompilerDirectivesPrint option has to be used together with the -XX:UnlockDiagnosticVMOptions option that unlocks diagnostic JVM options.</p>
<dl> 
<dt>-XX:CompileOnly=<i>methods</i></dt> 
<dd>Sets the list of methods (separated by commas) to which compilation should be restricted. Only the specified methods are compiled.</dd>
</dl>
<p>-XX:CompileOnly=method1,method2,...,methodN is an alias for:</p><dl> 
 
<dd> <pre>-XX:CompileCommand=compileonly,method1
-XX:CompileCommand=compileonly,method2
...
-XX:CompileCommand=compileonly,methodN
    </pre> </dd>
</dl> <dl> 
<dt>-XX:CompileThresholdScaling=<i>scale</i></dt> 
<dd>Provides unified control of first compilation. This option controls when methods are first compiled for both the tiered and the nontiered modes of operation. The CompileThresholdScaling option has a floating point value between 0 and +Inf and scales the thresholds corresponding to the current mode of operation (both tiered and nontiered). Setting CompileThresholdScaling to a value less than 1.0 results in earlier compilation while values greater than 1.0 delay compilation. Setting CompileThresholdScaling to 0 is equivalent to disabling compilation.</dd> 
<dt>-XX:+DoEscapeAnalysis</dt> 
<dd>Enables the use of escape analysis. This option is enabled by default. To disable the use of escape analysis, specify -XX:-DoEscapeAnalysis.</dd> 
<dt>-XX:InitialCodeCacheSize=<i>size</i></dt> 
<dd>Sets the initial code cache size (in bytes). Append the letter k or K to indicate kilobytes, m or M to indicate megabytes, or g or G to indicate gigabytes. The default value depends on the platform. The initial code cache size shouldn't be less than the system's minimal memory page size. The following example shows how to set the initial code cache size to 32 KB:</dd>
</dl> <p>-XX:InitialCodeCacheSize=32k</p> <dl> 
<dt>-XX:+Inline</dt> 
<dd>Enables method inlining. This option is enabled by default to increase performance. To disable method inlining, specify -XX:-Inline.</dd> 
<dt>-XX:InlineSmallCode=<i>size</i></dt> 
<dd>Sets the maximum code size (in bytes) for already compiled methods that may be inlined. This flag only applies to the C2 compiler. Append the letter k or K to indicate kilobytes, m or M to indicate megabytes, or g or G to indicate gigabytes. The default value depends on the platform and on whether tiered compilation is enabled. In the following example it is set to 1000 bytes:</dd>
</dl> <p>-XX:InlineSmallCode=1000</p> <dl> 
<dt>-XX:+LogCompilation</dt> 
<dd>Enables logging of compilation activity to a file named hotspot.log in the current working directory. You can specify a different log file path and name using the -XX:LogFile option.</dd>
</dl>
<p>By default, this option is disabled and compilation activity isn't logged. The -XX:+LogCompilation option has to be used together with the -XX:UnlockDiagnosticVMOptions option that unlocks diagnostic JVM options. You can enable verbose diagnostic output with a message printed to the console every time a method is compiled by using the -XX:+PrintCompilation option.</p>
<dl> 
<dt>-XX:FreqInlineSize=<i>size</i></dt> 
<dd>Sets the maximum bytecode size (in bytes) of a hot method to be inlined. This flag only applies to the C2 compiler. Append the letter k or K to indicate kilobytes, m or M to indicate megabytes, or g or G to indicate gigabytes. The default value depends on the platform. In the following example it is set to 325 bytes:</dd>
</dl> <p>-XX:FreqInlineSize=325</p> <dl> 
<dt>-XX:MaxInlineSize=<i>size</i></dt> 
<dd>Sets the maximum bytecode size (in bytes) of a cold method to be inlined. This flag only applies to the C2 compiler. Append the letter k or K to indicate kilobytes, m or M to indicate megabytes, or g or G to indicate gigabytes. By default, the maximum bytecode size is set to 35 bytes:</dd>
</dl> <p>-XX:MaxInlineSize=35</p> <dl> 
<dt>-XX:C1MaxInlineSize=<i>size</i></dt> 
<dd>Sets the maximum bytecode size (in bytes) of a cold method to be inlined. This flag only applies to the C1 compiler. Append the letter k or K to indicate kilobytes, m or M to indicate megabytes, or g or G to indicate gigabytes. By default, the maximum bytecode size is set to 35 bytes:</dd>
</dl> <p>-XX:MaxInlineSize=35</p> <dl> 
<dt>-XX:MaxTrivialSize=<i>size</i></dt> 
<dd>Sets the maximum bytecode size (in bytes) of a trivial method to be inlined. This flag only applies to the C2 compiler. Append the letter k or K to indicate kilobytes, m or M to indicate megabytes, or g or G to indicate gigabytes. By default, the maximum bytecode size of a trivial method is set to 6 bytes:</dd>
</dl> <p>-XX:MaxTrivialSize=6</p> <dl> 
<dt>-XX:C1MaxTrivialSize=<i>size</i></dt> 
<dd>Sets the maximum bytecode size (in bytes) of a trivial method to be inlined. This flag only applies to the C1 compiler. Append the letter k or K to indicate kilobytes, m or M to indicate megabytes, or g or G to indicate gigabytes. By default, the maximum bytecode size of a trivial method is set to 6 bytes:</dd>
</dl> <p>-XX:MaxTrivialSize=6</p> <dl> 
<dt>-XX:MaxNodeLimit=<i>nodes</i></dt> 
<dd>Sets the maximum number of nodes to be used during single method compilation. By default the value depends on the features enabled. In the following example the maximum number of nodes is set to 100,000:</dd>
</dl> <p>-XX:MaxNodeLimit=100000</p> <dl> 
<dt>-XX:NonNMethodCodeHeapSize=<i>size</i></dt> 
<dd>Sets the size in bytes of the code segment containing nonmethod code.</dd>
</dl>
<p>A nonmethod code segment containing nonmethod code, such as compiler buffers and the bytecode interpreter. This code type stays in the code cache forever. This flag is used only if -XX:SegmentedCodeCache is enabled.</p>
<dl> 
<dt>-XX:NonProfiledCodeHeapSize=<i>size</i></dt> 
<dd>Sets the size in bytes of the code segment containing nonprofiled methods. This flag is used only if -XX:SegmentedCodeCache is enabled.</dd> 
<dt>-XX:+OptimizeStringConcat</dt> 
<dd>Enables the optimization of String concatenation operations. This option is enabled by default. To disable the optimization of String concatenation operations, specify -XX:-OptimizeStringConcat.</dd> 
<dt>-XX:+PrintAssembly</dt> 
<dd>Enables printing of assembly code for bytecoded and native methods by using the external hsdis-&lt;arch&gt;.so or .dll library. For 64-bit VM on Windows, it's hsdis-amd64.dll. This lets you to see the generated code, which may help you to diagnose performance issues.</dd>
</dl>
<p>By default, this option is disabled and assembly code isn't printed. The -XX:+PrintAssembly option has to be used together with the -XX:UnlockDiagnosticVMOptions option that unlocks diagnostic JVM options.</p>
<dl> 
<dt>-XX:ProfiledCodeHeapSize=<i>size</i></dt> 
<dd>Sets the size in bytes of the code segment containing profiled methods. This flag is used only if -XX:SegmentedCodeCache is enabled.</dd> 
<dt>-XX:+PrintCompilation</dt> 
<dd>Enables verbose diagnostic output from the JVM by printing a message to the console every time a method is compiled. This lets you to see which methods actually get compiled. By default, this option is disabled and diagnostic output isn't printed.</dd>
</dl>
<p>You can also log compilation activity to a file by using the -XX:+LogCompilation option.</p>
<dl> 
<dt>-XX:+PrintInlining</dt> 
<dd>Enables printing of inlining decisions. This let's you see which methods are getting inlined.</dd>
</dl>
<p>By default, this option is disabled and inlining information isn't printed. The -XX:+PrintInlining option has to be used together with the -XX:+UnlockDiagnosticVMOptions option that unlocks diagnostic JVM options.</p>
<dl> 
<dt>-XX:ReservedCodeCacheSize=<i>size</i></dt> 
<dd>Sets the maximum code cache size (in bytes) for JIT-compiled code. Append the letter k or K to indicate kilobytes, m or M to indicate megabytes, or g or G to indicate gigabytes. The default maximum code cache size is 240 MB; if you disable tiered compilation with the option -XX:-TieredCompilation, then the default size is 48 MB. This option has a limit of 2 GB; otherwise, an error is generated. The maximum code cache size shouldn't be less than the initial code cache size; see the option -XX:InitialCodeCacheSize.</dd> 
<dt>-XX:+SegmentedCodeCache</dt> 
<dd>Enables segmentation of the code cache, without which the code cache consists of one large segment. With -XX:+SegmentedCodeCache, separate segments will be used for non-method, profiled method, and non-profiled method code. The segments are not resized at runtime. The advantages are better control of the memory footprint, reduced code fragmentation, and better CPU iTLB (instruction translation lookaside buffer) and instruction cache behavior due to improved locality.</dd>
</dl>
<p>The feature is enabled by default if tiered compilation is enabled (-XX:+TieredCompilation ) and the reserved code cache size (-XX:ReservedCodeCacheSize) is at least 240 MB.</p>
<dl> 
<dt>-XX:StartAggressiveSweepingAt=<i>percent</i></dt> 
<dd>Forces stack scanning of active methods to aggressively remove unused code when only the given percentage of the code cache is free. The default value is 10%.</dd> 
<dt>-XX:-TieredCompilation</dt> 
<dd>Disables the use of tiered compilation. By default, this option is enabled.</dd> 
<dt>-XX:UseSSE=<i>version</i></dt> 
<dd>Enables the use of SSE instruction set of a specified version. Is set by default to the highest supported version available (x86 only).</dd> 
<dt>-XX:UseAVX=<i>version</i></dt> 
<dd>Enables the use of AVX instruction set of a specified version. Is set by default to the highest supported version available (x86 only).</dd> 
<dt>-XX:+UseAES</dt> 
<dd>Enables hardware-based AES intrinsics for hardware that supports it. This option is on by default on hardware that has the necessary instructions. The -XX:+UseAES is used in conjunction with UseAESIntrinsics. Flags that control intrinsics now require the option -XX:+UnlockDiagnosticVMOptions.</dd> 
<dt>-XX:+UseAESIntrinsics</dt> 
<dd>Enables AES intrinsics. Specifying -XX:+UseAESIntrinsics is equivalent to also enabling -XX:+UseAES. To disable hardware-based AES intrinsics, specify -XX:-UseAES -XX:-UseAESIntrinsics. For example, to enable hardware AES, use the following flags:</dd>
</dl> <p>-XX:+UseAES -XX:+UseAESIntrinsics</p>
<p>Flags that control intrinsics now require the option -XX:+UnlockDiagnosticVMOptions.</p>
<dl> 
<dt>-XX:+UseAESCTRIntrinsics</dt> 
<dd>Analogous to -XX:+UseAESIntrinsics enables AES/CTR intrinsics.</dd> 
<dt>-XX:+UseGHASHIntrinsics</dt> 
<dd>Controls the use of GHASH intrinsics. Enabled by default on platforms that support the corresponding instructions. Flags that control intrinsics now require the option -XX:+UnlockDiagnosticVMOptions.</dd> 
<dt>-XX:+UseChaCha20Intrinsics</dt> 
<dd>Enable ChaCha20 intrinsics. This option is on by default for supported platforms. To disable ChaCha20 intrinsics, specify -XX:-UseChaCha20Intrinsics. Flags that control intrinsics now require the option -XX:+UnlockDiagnosticVMOptions.</dd> 
<dt>-XX:+UsePoly1305Intrinsics</dt> 
<dd>Enable Poly1305 intrinsics. This option is on by default for supported platforms. To disable Poly1305 intrinsics, specify -XX:-UsePoly1305Intrinsics. Flags that control intrinsics now require the option -XX:+UnlockDiagnosticVMOptions.</dd> 
<dt>-XX:+UseBASE64Intrinsics</dt> 
<dd>Controls the use of accelerated BASE64 encoding routines for java.util.Base64. Enabled by default on platforms that support it. Flags that control intrinsics now require the option -XX:+UnlockDiagnosticVMOptions.</dd> 
<dt>-XX:+UseAdler32Intrinsics</dt> 
<dd>Controls the use of Adler32 checksum algorithm intrinsic for java.util.zip.Adler32. Enabled by default on platforms that support it. Flags that control intrinsics now require the option -XX:+UnlockDiagnosticVMOptions.</dd> 
<dt>-XX:+UseCRC32Intrinsics</dt> 
<dd>Controls the use of CRC32 intrinsics for java.util.zip.CRC32. Enabled by default on platforms that support it. Flags that control intrinsics now require the option -XX:+UnlockDiagnosticVMOptions.</dd> 
<dt>-XX:+UseCRC32CIntrinsics</dt> 
<dd>Controls the use of CRC32C intrinsics for java.util.zip.CRC32C. Enabled by default on platforms that support it. Flags that control intrinsics now require the option -XX:+UnlockDiagnosticVMOptions.</dd> 
<dt>-XX:+UseSHA</dt> 
<dd>Enables hardware-based intrinsics for SHA crypto hash functions for some hardware. The UseSHA option is used in conjunction with the UseSHA1Intrinsics, UseSHA256Intrinsics, and UseSHA512Intrinsics options.</dd>
</dl>
<p>The UseSHA and UseSHA*Intrinsics flags are enabled by default on machines that support the corresponding instructions. This feature is applicable only when using the sun.security.provider.Sun provider for SHA operations. Flags that control intrinsics now require the option -XX:+UnlockDiagnosticVMOptions. To disable all hardware-based SHA intrinsics, specify the -XX:-UseSHA. To disable only a particular SHA intrinsic, use the appropriate corresponding option. For example: -XX:-UseSHA256Intrinsics.</p>
<dl> 
<dt>-XX:+UseSHA1Intrinsics</dt> 
<dd>Enables intrinsics for SHA-1 crypto hash function. Flags that control intrinsics now require the option -XX:+UnlockDiagnosticVMOptions.</dd> 
<dt>-XX:+UseSHA256Intrinsics</dt> 
<dd>Enables intrinsics for SHA-224 and SHA-256 crypto hash functions. Flags that control intrinsics now require the option -XX:+UnlockDiagnosticVMOptions.</dd> 
<dt>-XX:+UseSHA512Intrinsics</dt> 
<dd>Enables intrinsics for SHA-384 and SHA-512 crypto hash functions. Flags that control intrinsics now require the option -XX:+UnlockDiagnosticVMOptions.</dd> 
<dt>-XX:+UseMathExactIntrinsics</dt> 
<dd>Enables intrinsification of various java.lang.Math.*Exact() functions. Enabled by default. Flags that control intrinsics now require the option -XX:+UnlockDiagnosticVMOptions.</dd> 
<dt>-XX:+UseMultiplyToLenIntrinsic</dt> 
<dd>Enables intrinsification of BigInteger.multiplyToLen(). Enabled by default on platforms that support it. Flags that control intrinsics now require the option -XX:+UnlockDiagnosticVMOptions.</dd> 
<dt>-XX:+UseSquareToLenIntrinsic</dt> 
<dd>Enables intrinsification of BigInteger.squareToLen(). Enabled by default on platforms that support it. Flags that control intrinsics now require the option -XX:+UnlockDiagnosticVMOptions.</dd> 
<dt>-XX:+UseMulAddIntrinsic</dt> 
<dd>Enables intrinsification of BigInteger.mulAdd(). Enabled by default on platforms that support it. Flags that control intrinsics now require the option -XX:+UnlockDiagnosticVMOptions.</dd> 
<dt>-XX:+UseMontgomeryMultiplyIntrinsic</dt> 
<dd>Enables intrinsification of BigInteger.montgomeryMultiply(). Enabled by default on platforms that support it. Flags that control intrinsics now require the option -XX:+UnlockDiagnosticVMOptions.</dd> 
<dt>-XX:+UseMontgomerySquareIntrinsic</dt> 
<dd>Enables intrinsification of BigInteger.montgomerySquare(). Enabled by default on platforms that support it. Flags that control intrinsics now require the option -XX:+UnlockDiagnosticVMOptions.</dd> 
<dt>-XX:+UseCMoveUnconditionally</dt> 
<dd>Generates CMove (scalar and vector) instructions regardless of profitability analysis.</dd> 
<dt>-XX:+UseCodeCacheFlushing</dt> 
<dd>Enables flushing of the code cache before shutting down the compiler. This option is enabled by default. To disable flushing of the code cache before shutting down the compiler, specify -XX:-UseCodeCacheFlushing.</dd> 
<dt>-XX:+UseCondCardMark</dt> 
<dd>Enables checking if the card is already marked before updating the card table. This option is disabled by default. It should be used only on machines with multiple sockets, where it increases the performance of Java applications that rely on concurrent operations.</dd> 
<dt>-XX:+UseCountedLoopSafepoints</dt> 
<dd>Keeps safepoints in counted loops. Its default value depends on whether the selected garbage collector requires low latency safepoints.</dd> 
<dt>-XX:LoopStripMiningIter=<i>number_of_iterations</i></dt> 
<dd>Controls the number of iterations in the inner strip mined loop. Strip mining transforms counted loops into two level nested loops. Safepoints are kept in the outer loop while the inner loop can execute at full speed. This option controls the maximum number of iterations in the inner loop. The default value is 1,000.</dd> 
<dt>-XX:LoopStripMiningIterShortLoop=<i>number_of_iterations</i></dt> 
<dd>Controls loop strip mining optimization. Loops with the number of iterations less than specified will not have safepoints in them. Default value is 1/10th of -XX:LoopStripMiningIter.</dd> 
<dt>-XX:+UseFMA</dt> 
<dd>Enables hardware-based FMA intrinsics for hardware where FMA instructions are available (such as, Intel and ARM64). FMA intrinsics are generated for the java.lang.Math.fma(<i>a</i>, <i>b</i>, <i>c</i>) methods that calculate the value of ( <i>a</i> * <i>b</i> + <i>c</i> ) expressions.</dd> 
<dt>-XX:+UseSuperWord</dt> 
<dd>Enables the transformation of scalar operations into superword operations. Superword is a vectorization optimization. This option is enabled by default. To disable the transformation of scalar operations into superword operations, specify -XX:-UseSuperWord.</dd>
</dl> <h2>ADVANCED SERVICEABILITY OPTIONS FOR JAVA</h2>
<p>These java options provide the ability to gather system information and perform extensive debugging.</p>
<dl> 
<dt>-XX:+DisableAttachMechanism</dt> 
<dd>Disables the mechanism that lets tools attach to the JVM. By default, this option is disabled, meaning that the attach mechanism is enabled and you can use diagnostics and troubleshooting tools such as jcmd, jstack, jmap, and jinfo.</dd>
</dl> <p><b>Note:</b> The tools such as <b>jcmd</b>, <b>jinfo</b>, <b>jmap</b>, and <b>jstack</b> shipped with the JDK aren't supported when using the tools from one JDK version to troubleshoot a different JDK version.</p> <dl> 
<dt>-XX:+DTraceAllocProbes</dt> 
<dd><b>Linux and macOS:</b> Enable dtrace tool probes for object allocation.</dd> 
<dt>-XX:+DTraceMethodProbes</dt> 
<dd><b>Linux and macOS:</b> Enable dtrace tool probes for method-entry and method-exit.</dd> 
<dt>-XX:+DTraceMonitorProbes</dt> 
<dd><b>Linux and macOS:</b> Enable dtrace tool probes for monitor events.</dd> 
<dt>-XX:+HeapDumpOnOutOfMemoryError</dt> 
<dd>Enables the dumping of the Java heap to a file in the current directory by using the heap profiler (HPROF) when a java.lang.OutOfMemoryError exception is thrown by the JVM. You can explicitly set the heap dump file path and name using the -XX:HeapDumpPath option. By default, this option is disabled and the heap isn't dumped when an OutOfMemoryError exception is thrown. This applies only to OutOfMemoryError exceptions caused by Java Heap exhaustion; it does not apply to OutOfMemoryError exceptions thrown directly from Java code, nor by the JVM for other types of resource exhaustion (such as native thread creation errors).</dd> 
<dt>-XX:HeapDumpPath=<i>path</i></dt> 
<dd>Sets the path and file name for writing the heap dump provided by the heap profiler (HPROF) when the -XX:+HeapDumpOnOutOfMemoryError option is set. By default, the file is created in the current working directory, and it's named java_pid&lt;pid&gt;.hprof where &lt;pid&gt; is the identifier of the process that caused the error. The following example shows how to set the default file explicitly (%p represents the current process identifier):</dd>
</dl> <p>-XX:HeapDumpPath=./java_pid%p.hprof</p> <dl> 
<dt>•</dt> 
<dd><b>Non-Windows:</b> The following example shows how to set the heap dump file to /var/log/java/java_heapdump.hprof:</dd>
</dl> <p>-XX:HeapDumpPath=/var/log/java/java_heapdump.hprof</p> <dl> 
<dt>•</dt> 
<dd><b>Windows:</b> The following example shows how to set the heap dump file to C:/log/java/java_heapdump.log:</dd>
</dl> <p>-XX:HeapDumpPath=C:/log/java/java_heapdump.log</p> <dl> 
<dt>-XX:LogFile=<i>path</i></dt> 
<dd>Sets the path and file name to where log data is written. By default, the file is created in the current working directory, and it's named hotspot.log.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>Non-Windows:</b> The following example shows how to set the log file to /var/log/java/hotspot.log:</dd>
</dl> <p>-XX:LogFile=/var/log/java/hotspot.log</p> <dl> 
<dt>•</dt> 
<dd><b>Windows:</b> The following example shows how to set the log file to C:/log/java/hotspot.log:</dd>
</dl> <p>-XX:LogFile=C:/log/java/hotspot.log</p> <dl> 
<dt>-XX:+PrintClassHistogram</dt> 
<dd>Enables printing of a class instance histogram after one of the following events:</dd>
</dl> <ul> <li><b>Non-Windows:</b> Control+\ (SIGQUIT)</li> <li><b>Windows:</b> Control+C (SIGTERM) By default, this option is disabled. Setting this option is equivalent to running the jmap -histo command, or the jcmd <i>pid</i> GC.class_histogram command, where <i>pid</i> is the current Java process identifier.</li>
</ul> <dl> 
<dt>-XX:+PrintConcurrentLocks</dt> 
<dd>Enables printing of java.util.concurrent locks after one of the following events:</dd>
</dl> <ul> <li><b>Non-Windows:</b> Control+\ (SIGQUIT)</li> <li><b>Windows:</b> Control+C (SIGTERM) By default, this option is disabled. Setting this option is equivalent to running the jstack -l command or the jcmd <i>pid</i> Thread.print -l command, where <i>pid</i> is the current Java process identifier.</li>
</ul> <dl> 
<dt>-XX:+PrintFlagsRanges</dt> 
<dd>Prints the range specified and allows automatic testing of the values. See <b>Validate Java Virtual Machine Flag Arguments</b>.</dd> 
<dt>-XX:+PerfDataSaveToFile</dt> 
<dd>If enabled, saves <b>jstat</b> binary data when the Java application exits. This binary data is saved in a file named hsperfdata_<i>pid</i>, where <i>pid</i> is the process identifier of the Java application that you ran. Use the jstat command to display the performance data contained in this file as follows:</dd>
</dl> <p>jstat -class file:///<i>path</i>/hsperfdata_<i>pid</i></p> <p>jstat -gc file:///<i>path</i>/hsperfdata_<i>pid</i></p> <dl> 
<dt>-XX:+UsePerfData</dt> 
<dd>Enables the perfdata feature. This option is enabled by default to allow JVM monitoring and performance testing. Disabling it suppresses the creation of the hsperfdata_userid directories. To disable the perfdata feature, specify -XX:-UsePerfData.</dd>
</dl> <h2>ADVANCED GARBAGE COLLECTION OPTIONS FOR JAVA</h2>
<p>These java options control how garbage collection (GC) is performed by the Java HotSpot VM.</p>
<dl> 
<dt>-XX:+AggressiveHeap</dt> 
<dd>Enables Java heap optimization. This sets various parameters to be optimal for long-running jobs with intensive memory allocation, based on the configuration of the computer (RAM and CPU). By default, the option is disabled and the heap sizes are configured less aggressively.</dd> 
<dt>-XX:+AlwaysPreTouch</dt> 
<dd>Requests the VM to touch every page on the Java heap after requesting it from the operating system and before handing memory out to the application. By default, this option is disabled and all pages are committed as the application uses the heap space.</dd> 
<dt>-XX:ConcGCThreads=<i>threads</i></dt> 
<dd>Sets the number of threads used for concurrent GC. Sets <i></i><i>threads</i><i></i> to approximately 1/4 of the number of parallel garbage collection threads. The default value depends on the number of CPUs available to the JVM.</dd>
</dl>
<p>For example, to set the number of threads for concurrent GC to 2, specify the following option:</p>
<p>-XX:ConcGCThreads=2</p> <dl> 
<dt>-XX:+DisableExplicitGC</dt> 
<dd>Enables the option that disables processing of calls to the System.gc() method. This option is disabled by default, meaning that calls to System.gc() are processed. If processing of calls to System.gc() is disabled, then the JVM still performs GC when necessary.</dd> 
<dt>-XX:+ExplicitGCInvokesConcurrent</dt> 
<dd>Enables invoking of concurrent GC by using the System.gc() request. This option is disabled by default and can be enabled only with the -XX:+UseG1GC option.</dd> 
<dt>-XX:G1AdaptiveIHOPNumInitialSamples=<i>number</i></dt> 
<dd>When -XX:UseAdaptiveIHOP is enabled, this option sets the number of completed marking cycles used to gather samples until G1 adaptively determines the optimum value of -XX:InitiatingHeapOccupancyPercent. Before, G1 uses the value of -XX:InitiatingHeapOccupancyPercent directly for this purpose. The default value is 3.</dd> 
<dt>-XX:G1HeapRegionSize=<i>size</i></dt> 
<dd>Sets the size of the regions into which the Java heap is subdivided when using the garbage-first (G1) collector. The value is a power of 2 and can range from 1 MB to 32 MB. The default region size is determined ergonomically based on the heap size with a goal of approximately 2048 regions.</dd>
</dl>
<p>The following example sets the size of the subdivisions to 16 MB:</p>
<p>-XX:G1HeapRegionSize=16m</p> <dl> 
<dt>-XX:G1HeapWastePercent=<i>percent</i></dt> 
<dd>Sets the percentage of heap that you're willing to waste. The Java HotSpot VM doesn't initiate the mixed garbage collection cycle when the reclaimable percentage is less than the heap waste percentage. The default is 5 percent.</dd> 
<dt>-XX:G1MaxNewSizePercent=<i>percent</i></dt> 
<dd>Sets the percentage of the heap size to use as the maximum for the young generation size. The default value is 60 percent of your Java heap.</dd>
</dl>
<p>This is an experimental flag. This setting replaces the -XX:DefaultMaxNewGenPercent setting.</p>
<dl> 
<dt>-XX:G1MixedGCCountTarget=<i>number</i></dt> 
<dd>Sets the target number of mixed garbage collections after a marking cycle to collect old regions with at most G1MixedGCLIveThresholdPercent live data. The default is 8 mixed garbage collections. The goal for mixed collections is to be within this target number.</dd> 
<dt>-XX:G1MixedGCLiveThresholdPercent=<i>percent</i></dt> 
<dd>Sets the occupancy threshold for an old region to be included in a mixed garbage collection cycle. The default occupancy is 85 percent.</dd>
</dl>
<p>This is an experimental flag. This setting replaces the -XX:G1OldCSetRegionLiveThresholdPercent setting.</p>
<dl> 
<dt>-XX:G1NewSizePercent=<i>percent</i></dt> 
<dd>Sets the percentage of the heap to use as the minimum for the young generation size. The default value is 5 percent of your Java heap.</dd>
</dl>
<p>This is an experimental flag. This setting replaces the -XX:DefaultMinNewGenPercent setting.</p>
<dl> 
<dt>-XX:G1OldCSetRegionThresholdPercent=<i>percent</i></dt> 
<dd>Sets an upper limit on the number of old regions to be collected during a mixed garbage collection cycle. The default is 10 percent of the Java heap.</dd> 
<dt>-XX:G1ReservePercent=<i>percent</i></dt> 
<dd>Sets the percentage of the heap (0 to 50) that's reserved as a false ceiling to reduce the possibility of promotion failure for the G1 collector. When you increase or decrease the percentage, ensure that you adjust the total Java heap by the same amount. By default, this option is set to 10%.</dd>
</dl>
<p>The following example sets the reserved heap to 20%:</p>
<p>-XX:G1ReservePercent=20</p> <dl> 
<dt>-XX:+G1UseAdaptiveIHOP</dt> 
<dd>Controls adaptive calculation of the old generation occupancy to start background work preparing for an old generation collection. If enabled, G1 uses -XX:InitiatingHeapOccupancyPercent for the first few times as specified by the value of -XX:G1AdaptiveIHOPNumInitialSamples, and after that adaptively calculates a new optimum value for the initiating occupancy automatically. Otherwise, the old generation collection process always starts at the old generation occupancy determined by -XX:InitiatingHeapOccupancyPercent.</dd>
</dl>
<p>The default is enabled.</p>
<dl> 
<dt>-XX:InitialHeapSize=<i>size</i></dt> 
<dd>Sets the initial size (in bytes) of the memory allocation pool. This value must be either 0, or a multiple of 1024 and greater than 1 MB. Append the letter k or K to indicate kilobytes, m or M to indicate megabytes, or g or G to indicate gigabytes. The default value is selected at run time based on the system configuration.</dd>
</dl>
<p>The following examples show how to set the size of allocated memory to 6 MB using various units:</p><dl> 
 
<dd> <pre>-XX:InitialHeapSize=6291456
-XX:InitialHeapSize=6144k
-XX:InitialHeapSize=6m
    </pre> If you set this option to 0, then the initial size is set as the sum of the sizes allocated for the old generation and the young generation. The size of the heap for the young generation can be set using the -XX:NewSize option. Note that the -Xms option sets both the minimum and the initial heap size of the heap. If -Xms appears after -XX:InitialHeapSize on the command line, then the initial heap size gets set to the value specified with -Xms.</dd>
</dl> <dl> 
<dt>-XX:InitialRAMPercentage=<i>percent</i></dt> 
<dd>Sets the initial amount of memory that the JVM will use for the Java heap before applying ergonomics heuristics as a percentage of the maximum amount determined as described in the -XX:MaxRAM option. The default value is 1.5625 percent.</dd>
</dl>
<p>The following example shows how to set the percentage of the initial amount of memory used for the Java heap:</p>
<p>-XX:InitialRAMPercentage=5</p> <dl> 
<dt>-XX:InitialSurvivorRatio=<i>ratio</i></dt> 
<dd>Sets the initial survivor space ratio used by the throughput garbage collector (which is enabled by the -XX:+UseParallelGC option). Adaptive sizing is enabled by default with the throughput garbage collector by using the -XX:+UseParallelGC option, and the survivor space is resized according to the application behavior, starting with the initial value. If adaptive sizing is disabled (using the -XX:-UseAdaptiveSizePolicy option), then the -XX:SurvivorRatio option should be used to set the size of the survivor space for the entire execution of the application.</dd>
</dl>
<p>The following formula can be used to calculate the initial size of survivor space (S) based on the size of the young generation (Y), and the initial survivor space ratio (R):</p>
<p>S=Y/(R+2)</p>
<p>The 2 in the equation denotes two survivor spaces. The larger the value specified as the initial survivor space ratio, the smaller the initial survivor space size. By default, the initial survivor space ratio is set to 8. If the default value for the young generation space size is used (2 MB), then the initial size of the survivor space is 0.2 MB. The following example shows how to set the initial survivor space ratio to 4:</p>
<p>-XX:InitialSurvivorRatio=4</p> <dl> 
<dt>-XX:InitiatingHeapOccupancyPercent=<i>percent</i></dt> 
<dd>Sets the percentage of the old generation occupancy (0 to 100) at which to start the first few concurrent marking cycles for the G1 garbage collector.</dd>
</dl>
<p>By default, the initiating value is set to 45%. A value of 0 implies nonstop concurrent GC cycles from the beginning until G1 adaptively sets this value. See also the -XX:G1UseAdaptiveIHOP and -XX:G1AdaptiveIHOPNumInitialSamples options. The following example shows how to set the initiating heap occupancy to 75%:</p>
<p>-XX:InitiatingHeapOccupancyPercent=75</p> <dl> 
<dt>-XX:MaxGCPauseMillis=<i>time</i></dt> 
<dd>Sets a target for the maximum GC pause time (in milliseconds). This is a soft goal, and the JVM will make its best effort to achieve it. The specified value doesn't adapt to your heap size. By default, for G1 the maximum pause time target is 200 milliseconds. The other generational collectors do not use a pause time goal by default.</dd>
</dl>
<p>The following example shows how to set the maximum target pause time to 500 ms:</p>
<p>-XX:MaxGCPauseMillis=500</p> <dl> 
<dt>-XX:MaxHeapSize=<i>size</i></dt> 
<dd>Sets the maximum size (in byes) of the memory allocation pool. This value must be a multiple of 1024 and greater than 2 MB. Append the letter k or K to indicate kilobytes, m or M to indicate megabytes, or g or G to indicate gigabytes. The default value is selected at run time based on the system configuration. For server deployments, the options -XX:InitialHeapSize and -XX:MaxHeapSize are often set to the same value.</dd>
</dl>
<p>The following examples show how to set the maximum allowed size of allocated memory to 80 MB using various units:</p><dl> 
 
<dd> <pre>-XX:MaxHeapSize=83886080
-XX:MaxHeapSize=81920k
-XX:MaxHeapSize=80m
    </pre> The -XX:MaxHeapSize option is equivalent to -Xmx.</dd>
</dl> <dl> 
<dt>-XX:MaxHeapFreeRatio=<i>percent</i></dt> 
<dd>Sets the maximum allowed percentage of free heap space (0 to 100) after a GC event. If free heap space expands above this value, then the heap is shrunk. By default, this value is set to 70%.</dd>
</dl>
<p>Minimize the Java heap size by lowering the values of the parameters MaxHeapFreeRatio (default value is 70%) and MinHeapFreeRatio (default value is 40%) with the command-line options -XX:MaxHeapFreeRatio and -XX:MinHeapFreeRatio. Lowering MaxHeapFreeRatio to as low as 10% and MinHeapFreeRatio to 5% has successfully reduced the heap size without too much performance regression; however, results may vary greatly depending on your application. Try different values for these parameters until they're as low as possible yet still retain acceptable performance.</p>
<p>-XX:MaxHeapFreeRatio=10 -XX:MinHeapFreeRatio=5</p>
<p>Customers trying to keep the heap small should also add the option -XX:-ShrinkHeapInSteps. See <b>Performance Tuning Examples</b> for a description of using this option to keep the Java heap small by reducing the dynamic footprint for embedded applications.</p>
<dl> 
<dt>-XX:MaxMetaspaceSize=<i>size</i></dt> 
<dd>Sets the maximum amount of native memory that can be allocated for class metadata. By default, the size isn't limited. The amount of metadata for an application depends on the application itself, other running applications, and the amount of memory available on the system.</dd>
</dl>
<p>The following example shows how to set the maximum class metadata size to 256 MB:</p>
<p>-XX:MaxMetaspaceSize=256m</p> <dl> 
<dt>-XX:MaxNewSize=<i>size</i></dt> 
<dd>Sets the maximum size (in bytes) of the heap for the young generation (nursery). The default value is set ergonomically.</dd> 
<dt>-XX:MaxRAM=<i>size</i></dt> 
<dd>Sets the maximum amount of memory that the JVM may use for the Java heap before applying ergonomics heuristics. The default value is the maximum amount of available memory to the JVM process or 128 GB, whichever is lower.</dd>
</dl>
<p>The maximum amount of available memory to the JVM process is the minimum of the machine's physical memory and any constraints set by the environment (e.g. container). Specifying this option disables automatic use of compressed oops if the combined result of this and other options influencing the maximum amount of memory is larger than the range of memory addressable by compressed oops. See -XX:UseCompressedOops for further information about compressed oops. The following example shows how to set the maximum amount of available memory for sizing the Java heap to 2 GB:</p>
<p>-XX:MaxRAM=2G</p> <dl> 
<dt>-XX:MaxRAMPercentage=<i>percent</i></dt> 
<dd>Sets the maximum amount of memory that the JVM may use for the Java heap before applying ergonomics heuristics as a percentage of the maximum amount determined as described in the -XX:MaxRAM option. The default value is 25 percent.</dd>
</dl>
<p>Specifying this option disables automatic use of compressed oops if the combined result of this and other options influencing the maximum amount of memory is larger than the range of memory addressable by compressed oops. See -XX:UseCompressedOops for further information about compressed oops. The following example shows how to set the percentage of the maximum amount of memory used for the Java heap:</p>
<p>-XX:MaxRAMPercentage=75</p> <dl> 
<dt>-XX:MinRAMPercentage=<i>percent</i></dt> 
<dd>Sets the maximum amount of memory that the JVM may use for the Java heap before applying ergonomics heuristics as a percentage of the maximum amount determined as described in the -XX:MaxRAM option for small heaps. A small heap is a heap of approximately 125 MB. The default value is 50 percent.</dd>
</dl>
<p>The following example shows how to set the percentage of the maximum amount of memory used for the Java heap for small heaps:</p>
<p>-XX:MinRAMPercentage=75</p> <dl> 
<dt>-XX:MaxTenuringThreshold=<i>threshold</i></dt> 
<dd>Sets the maximum tenuring threshold for use in adaptive GC sizing. The largest value is 15. The default value is 15 for the parallel (throughput) collector.</dd>
</dl>
<p>The following example shows how to set the maximum tenuring threshold to 10:</p>
<p>-XX:MaxTenuringThreshold=10</p> <dl> 
<dt>-XX:MetaspaceSize=<i>size</i></dt> 
<dd>Sets the size of the allocated class metadata space that triggers a garbage collection the first time it's exceeded. This threshold for a garbage collection is increased or decreased depending on the amount of metadata used. The default size depends on the platform.</dd> 
<dt>-XX:MinHeapFreeRatio=<i>percent</i></dt> 
<dd>Sets the minimum allowed percentage of free heap space (0 to 100) after a GC event. If free heap space falls below this value, then the heap is expanded. By default, this value is set to 40%.</dd>
</dl>
<p>Minimize Java heap size by lowering the values of the parameters MaxHeapFreeRatio (default value is 70%) and MinHeapFreeRatio (default value is 40%) with the command-line options -XX:MaxHeapFreeRatio and -XX:MinHeapFreeRatio. Lowering MaxHeapFreeRatio to as low as 10% and MinHeapFreeRatio to 5% has successfully reduced the heap size without too much performance regression; however, results may vary greatly depending on your application. Try different values for these parameters until they're as low as possible, yet still retain acceptable performance.</p>
<p>-XX:MaxHeapFreeRatio=10 -XX:MinHeapFreeRatio=5</p>
<p>Customers trying to keep the heap small should also add the option -XX:-ShrinkHeapInSteps. See <b>Performance Tuning Examples</b> for a description of using this option to keep the Java heap small by reducing the dynamic footprint for embedded applications.</p>
<dl> 
<dt>-XX:MinHeapSize=<i>size</i></dt> 
<dd>Sets the minimum size (in bytes) of the memory allocation pool. This value must be either 0, or a multiple of 1024 and greater than 1 MB. Append the letter k or K to indicate kilobytes, m or M to indicate megabytes, or g or G to indicate gigabytes. The default value is selected at run time based on the system configuration.</dd>
</dl>
<p>The following examples show how to set the minimum size of allocated memory to 6 MB using various units:</p><dl> 
 
<dd> <pre>-XX:MinHeapSize=6291456
-XX:MinHeapSize=6144k
-XX:MinHeapSize=6m
    </pre> If you set this option to 0, then the minimum size is set to the same value as the initial size.</dd>
</dl> <dl> 
<dt>-XX:NewRatio=<i>ratio</i></dt> 
<dd>Sets the ratio between young and old generation sizes. By default, this option is set to 2. The following example shows how to set the young-to-old ratio to 1:</dd>
</dl> <p>-XX:NewRatio=1</p> <dl> 
<dt>-XX:NewSize=<i>size</i></dt> 
<dd>Sets the initial size (in bytes) of the heap for the young generation (nursery). Append the letter k or K to indicate kilobytes, m or M to indicate megabytes, or g or G to indicate gigabytes.</dd>
</dl>
<p>The young generation region of the heap is used for new objects. GC is performed in this region more often than in other regions. If the size for the young generation is too low, then a large number of minor GCs are performed. If the size is too high, then only full GCs are performed, which can take a long time to complete. It is recommended that you keep the size for the young generation greater than 25% and less than 50% of the overall heap size. The following examples show how to set the initial size of the young generation to 256 MB using various units:</p><dl> 
 
<dd> <pre>-XX:NewSize=256m
-XX:NewSize=262144k
-XX:NewSize=268435456
    </pre> The -XX:NewSize option is equivalent to -Xmn.</dd>
</dl> <dl> 
<dt>-XX:ParallelGCThreads=<i>threads</i></dt> 
<dd>Sets the number of the stop-the-world (STW) worker threads. The default value depends on the number of CPUs available to the JVM and the garbage collector selected.</dd>
</dl>
<p>For example, to set the number of threads for G1 GC to 2, specify the following option:</p>
<p>-XX:ParallelGCThreads=2</p> <dl> 
<dt>-XX:+ParallelRefProcEnabled</dt> 
<dd>Enables parallel reference processing. By default, collectors employing multiple threads perform parallel reference processing if the number of parallel threads to use is larger than one. The option is available only when the throughput or G1 garbage collector is used (-XX:+UseParallelGC or -XX:+UseG1GC). Other collectors employing multiple threads always perform reference processing in parallel.</dd> 
<dt>-XX:+PrintAdaptiveSizePolicy</dt> 
<dd>Enables printing of information about adaptive-generation sizing. By default, this option is disabled.</dd> 
<dt>-XX:SoftRefLRUPolicyMSPerMB=<i>time</i></dt> 
<dd>Sets the amount of time (in milliseconds) a softly reachable object is kept active on the heap after the last time it was referenced. The default value is one second of lifetime per free megabyte in the heap. The -XX:SoftRefLRUPolicyMSPerMB option accepts integer values representing milliseconds per one megabyte of the current heap size (for Java HotSpot Client VM) or the maximum possible heap size (for Java HotSpot Server VM). This difference means that the Client VM tends to flush soft references rather than grow the heap, whereas the Server VM tends to grow the heap rather than flush soft references. In the latter case, the value of the -Xmx option has a significant effect on how quickly soft references are garbage collected.</dd>
</dl>
<p>The following example shows how to set the value to 2.5 seconds: -XX:SoftRefLRUPolicyMSPerMB=2500</p>
<dl> 
<dt>-XX:-ShrinkHeapInSteps</dt> 
<dd>Incrementally reduces the Java heap to the target size, specified by the option -XX:MaxHeapFreeRatio. This option is enabled by default. If disabled, then it immediately reduces the Java heap to the target size instead of requiring multiple garbage collection cycles. Disable this option if you want to minimize the Java heap size. You will likely encounter performance degradation when this option is disabled.</dd>
</dl>
<p>See <b>Performance Tuning Examples</b> for a description of using the MaxHeapFreeRatio option to keep the Java heap small by reducing the dynamic footprint for embedded applications.</p>
<dl> 
<dt>-XX:StringDeduplicationAgeThreshold=<i>threshold</i></dt> 
<dd>Identifies String objects reaching the specified age that are considered candidates for deduplication. An object's age is a measure of how many times it has survived garbage collection. This is sometimes referred to as tenuring.</dd>
</dl> <p><b>Note:</b> String objects that are promoted to an old heap region before this age has been reached are always considered candidates for deduplication. The default value for this option is 3. See the -XX:+UseStringDeduplication option.</p> <dl> 
<dt>-XX:SurvivorRatio=<i>ratio</i></dt> 
<dd>Sets the ratio between eden space size and survivor space size. By default, this option is set to 8. The following example shows how to set the eden/survivor space ratio to 4:</dd>
</dl> <p>-XX:SurvivorRatio=4</p> <dl> 
<dt>-XX:TargetSurvivorRatio=<i>percent</i></dt> 
<dd>Sets the desired percentage of survivor space (0 to 100) used after young garbage collection. By default, this option is set to 50%.</dd>
</dl>
<p>The following example shows how to set the target survivor space ratio to 30%:</p>
<p>-XX:TargetSurvivorRatio=30</p> <dl> 
<dt>-XX:TLABSize=<i>size</i></dt> 
<dd>Sets the initial size (in bytes) of a thread-local allocation buffer (TLAB). Append the letter k or K to indicate kilobytes, m or M to indicate megabytes, or g or G to indicate gigabytes. If this option is set to 0, then the JVM selects the initial size automatically.</dd>
</dl>
<p>The following example shows how to set the initial TLAB size to 512 KB:</p>
<p>-XX:TLABSize=512k</p> <dl> 
<dt>-XX:+UseAdaptiveSizePolicy</dt> 
<dd>Enables the use of adaptive generation sizing. This option is enabled by default. To disable adaptive generation sizing, specify -XX:-UseAdaptiveSizePolicy and set the size of the memory allocation pool explicitly. See the -XX:SurvivorRatio option.</dd> 
<dt>-XX:+UseG1GC</dt> 
<dd>Enables the use of the garbage-first (G1) garbage collector. It's a server-style garbage collector, targeted for multiprocessor machines with a large amount of RAM. This option meets GC pause time goals with high probability, while maintaining good throughput. The G1 collector is recommended for applications requiring large heaps (sizes of around 6 GB or larger) with limited GC latency requirements (a stable and predictable pause time below 0.5 seconds). By default, this option is enabled and G1 is used as the default garbage collector.</dd> 
<dt>-XX:+UseGCOverheadLimit</dt> 
<dd>Enables the use of a policy that limits the proportion of time spent by the JVM on GC before an OutOfMemoryError exception is thrown. This option is enabled, by default, and the parallel GC will throw an OutOfMemoryError if more than 98% of the total time is spent on garbage collection and less than 2% of the heap is recovered. When the heap is small, this feature can be used to prevent applications from running for long periods of time with little or no progress. To disable this option, specify the option -XX:-UseGCOverheadLimit.</dd> 
<dt>-XX:+UseNUMA</dt> 
<dd>Enables performance optimization of an application on a machine with nonuniform memory architecture (NUMA) by increasing the application's use of lower latency memory. The default value for this option depends on the garbage collector.</dd> 
<dt>-XX:+UseParallelGC</dt> 
<dd>Enables the use of the parallel scavenge garbage collector (also known as the throughput collector) to improve the performance of your application by leveraging multiple processors.</dd>
</dl>
<p>By default, this option is disabled and the default collector is used.</p>
<dl> 
<dt>-XX:+UseSerialGC</dt> 
<dd>Enables the use of the serial garbage collector. This is generally the best choice for small and simple applications that don't require any special functionality from garbage collection. By default, this option is disabled and the default collector is used.</dd> 
<dt>-XX:+UseStringDeduplication</dt> 
<dd>Enables string deduplication. By default, this option is disabled. To use this option, you must enable the garbage-first (G1) garbage collector.</dd>
</dl>
<p>String deduplication reduces the memory footprint of String objects on the Java heap by taking advantage of the fact that many String objects are identical. Instead of each String object pointing to its own character array, identical String objects can point to and share the same character array.</p>
<dl> 
<dt>-XX:+UseTLAB</dt> 
<dd>Enables the use of thread-local allocation blocks (TLABs) in the young generation space. This option is enabled by default. To disable the use of TLABs, specify the option -XX:-UseTLAB.</dd> 
<dt>-XX:+UseZGC</dt> 
<dd>Enables the use of the Z garbage collector (ZGC). This is a low latency garbage collector, providing max pause times of a few milliseconds, at some throughput cost. Pause times are independent of what heap size is used. Supports heap sizes from 8MB to 16TB.</dd> 
<dt>-XX:ZAllocationSpikeTolerance=<i>factor</i></dt> 
<dd>Sets the allocation spike tolerance for ZGC. By default, this option is set to 2.0. This factor describes the level of allocation spikes to expect. For example, using a factor of 3.0 means the current allocation rate can be expected to triple at any time.</dd> 
<dt>-XX:ZCollectionInterval=<i>seconds</i></dt> 
<dd>Sets the maximum interval (in seconds) between two GC cycles when using ZGC. By default, this option is set to 0 (disabled).</dd> 
<dt>-XX:ZFragmentationLimit=<i>percent</i></dt> 
<dd>Sets the maximum acceptable heap fragmentation (in percent) for ZGC. By default, this option is set to 25. Using a lower value will cause the heap to be compacted more aggressively, to reclaim more memory at the cost of using more CPU time.</dd> 
<dt>-XX:+ZProactive</dt> 
<dd>Enables proactive GC cycles when using ZGC. By default, this option is enabled. ZGC will start a proactive GC cycle if doing so is expected to have minimal impact on the running application. This is useful if the application is mostly idle or allocates very few objects, but you still want to keep the heap size down and allow reference processing to happen even when there are a lot of free space on the heap.</dd> 
<dt>-XX:+ZUncommit</dt> 
<dd>Enables uncommitting of unused heap memory when using ZGC. By default, this option is enabled. Uncommitting unused heap memory will lower the memory footprint of the JVM, and make that memory available for other processes to use.</dd> 
<dt>-XX:ZUncommitDelay=<i>seconds</i></dt> 
<dd>Sets the amount of time (in seconds) that heap memory must have been unused before being uncommitted. By default, this option is set to 300 (5 minutes). Committing and uncommitting memory are relatively expensive operations. Using a lower value will cause heap memory to be uncommitted earlier, at the risk of soon having to commit it again.</dd> 
<dt>-XX:+UseShenandoahGC</dt> 
<dd>Enables the use of the Shenandoah garbage collector. This is a low pause time, concurrent garbage collector. Its pause times are not proportional to the size of the heap. Shenandoah garbage collector can work with compressed pointers. See -XX:UseCompressedOops for further information about compressed pointers.</dd> 
<dt>-XX:ShenandoahGCMode=<i>mode</i></dt> 
<dd>Sets the GC mode for Shenandoah GC to use. By default, this option is set to satb. Among other things, this defines which barriers are in use. Possible mode values include the following:</dd>
</dl> <dl> 
<dt>satb</dt> 
<dd>Snapshot-at-the-beginning concurrent GC (three pass mark-evac-update). It is a single generation GC.</dd> 
<dt>generational</dt> 
<dd>It is also a snapshot-at-the-beginning and concurrent GC, but it is generational. Please see <b>JEP 404</b> [https://openjdk.org/jeps/404] and <b>JEP</b> <b>521</b> [https://openjdk.org/jeps/521] for its advantages and risks.</dd>
</dl> <dl> 
<dt>-XX:ShenandoahGCHeuristics=<i>heuristics</i></dt> 
<dd>Sets the heuristics for Shenandoah GC to use. By default, this option is set to adaptive. This fine-tunes the GC mode selected, by choosing when to start the GC, how much to process on each cycle, and what other features to automatically enable. When -XX:ShenandoahGCMode is generational, the only supported option is the default, adaptive.</dd>
</dl>
<p>Possible heuristics are the following:</p><dl> 
<dt>adaptive</dt> 
<dd>To maintain the given amount of free heap at all times, even during the GC cycle.</dd> 
<dt>static</dt> 
<dd>Trigger GC when free heap falls below a specified threshold.</dd> 
<dt>compact</dt> 
<dd>Run GC more frequently and with deeper targets to free up more memory.</dd>
</dl> <h2>DEPRECATED JAVA OPTIONS</h2>
<p>These java options are deprecated and might be removed in a future JDK release. They're still accepted and acted upon, but a warning is issued when they're used.</p>
<dl> 
<dt>-Xloggc:<i>filename</i></dt> 
<dd>Sets the file to which verbose GC events information should be redirected for logging. The -Xloggc option overrides -verbose:gc if both are given with the same java command. -Xloggc:<i>filename</i> is replaced by -Xlog:gc:<i>filename</i>. See Enable Logging with the JVM Unified Logging Framework.</dd>
</dl>
<p>Example: -Xlog:gc:garbage-collection.log</p>
<dl> 
<dt>-XX:+FlightRecorder</dt> 
<dd>Enables the use of Java Flight Recorder (JFR) during the runtime of the application. Since JDK 8u40 this option has not been required to use JFR.</dd>
</dl> <h2>OBSOLETE JAVA OPTIONS</h2>
<p>These java options are still accepted but ignored, and a warning is issued when they're used.</p>
<dl> 
<dt>--illegal-access=<i>parameter</i></dt> 
<dd>Controlled <i>relaxed strong encapsulation</i>, as defined in <b>JEP 261</b> [https://openjdk.org/jeps/261#Relaxed-strong-encapsulation]. This option was deprecated in JDK 16 by <b>JEP 396</b> [https://openjdk.org/jeps/396] and made obsolete in JDK 17 by <b>JEP</b> <b>403</b> [https://openjdk.org/jeps/403].</dd>
</dl> <h2>REMOVED JAVA OPTIONS</h2>
<p>These java options have been removed in JDK 25 and using them results in an error of:</p> <p>Unrecognized VM option <i>option-name</i></p> <dl> 
<dt>-XX:RTMAbortRatio=<i>abort_ratio</i></dt> 
<dd>Specifies the RTM abort ratio is specified as a percentage (%) of all executed RTM transactions. If a number of aborted transactions becomes greater than this ratio, then the compiled code is deoptimized. This ratio is used when the -XX:+UseRTMDeopt option is enabled. The default value of this option is 50. This means that the compiled code is deoptimized if 50% of all transactions are aborted.</dd> 
<dt>-XX:RTMRetryCount=<i>number_of_retries</i></dt> 
<dd>Specifies the number of times that the RTM locking code is retried, when it is aborted or busy, before falling back to the normal locking mechanism. The default value for this option is 5. The -XX:UseRTMLocking option must be enabled.</dd> 
<dt>-XX:+UseRTMDeopt</dt> 
<dd>Autotunes RTM locking depending on the abort ratio. This ratio is specified by the -XX:RTMAbortRatio option. If the number of aborted transactions exceeds the abort ratio, then the method containing the lock is deoptimized and recompiled with all locks as normal locks. This option is disabled by default. The -XX:+UseRTMLocking option must be enabled.</dd> 
<dt>-XX:+UseRTMLocking</dt> 
<dd>Generates Restricted Transactional Memory (RTM) locking code for all inflated locks, with the normal locking mechanism as the fallback handler. This option is disabled by default. Options related to RTM are available only on x86 CPUs that support Transactional Synchronization Extensions (TSX).</dd>
</dl>
<p>RTM is part of Intel's TSX, which is an x86 instruction set extension and facilitates the creation of multithreaded applications. RTM introduces the new instructions XBEGIN, XABORT, XEND, and XTEST. The XBEGIN and XEND instructions enclose a set of instructions to run as a transaction. If no conflict is found when running the transaction, then the memory and register modifications are committed together at the XEND instruction. The XABORT instruction can be used to explicitly abort a transaction and the XTEST instruction checks if a set of instructions is being run in a transaction. A lock on a transaction is inflated when another thread tries to access the same transaction, thereby blocking the thread that didn't originally request access to the transaction. RTM requires that a fallback set of operations be specified in case a transaction aborts or fails. An RTM lock is a lock that has been delegated to the TSX's system. RTM improves performance for highly contended locks with low conflict in a critical region (which is code that must not be accessed by more than one thread concurrently). RTM also improves the performance of coarse-grain locking, which typically doesn't perform well in multithreaded applications. (Coarse-grain locking is the strategy of holding locks for long periods to minimize the overhead of taking and releasing locks, while fine-grained locking is the strategy of trying to achieve maximum parallelism by locking only when necessary and unlocking as soon as possible.) Also, for lightly contended locks that are used by different threads, RTM can reduce false cache line sharing, also known as cache line ping-pong. This occurs when multiple threads from different processors are accessing different resources, but the resources share the same cache line. As a result, the processors repeatedly invalidate the cache lines of other processors, which forces them to read from main memory instead of their cache.</p>
<p>For the lists and descriptions of options removed in previous releases see the <i>Removed Java Options</i> section in:</p>
<ul> <li><b>The </b><b>java</b><b> Command, Release 24</b> [https://docs.oracle.com/en/java/javase/24/docs/specs/man/java.html]</li> <li><b>The </b><b>java</b><b> Command, Release 23</b> [https://docs.oracle.com/en/java/javase/23/docs/specs/man/java.html]</li> <li><b>The </b><b>java</b><b> Command, Release 22</b> [https://docs.oracle.com/en/java/javase/22/docs/specs/man/java.html]</li> <li><b>The </b><b>java</b><b> Command, Release 21</b> [https://docs.oracle.com/en/java/javase/21/docs/specs/man/java.html]</li> <li><b>The </b><b>java</b><b> Command, Release 20</b> [https://docs.oracle.com/en/java/javase/20/docs/specs/man/java.html]</li> <li><b>The </b><b>java</b><b> Command, Release 19</b> [https://docs.oracle.com/en/java/javase/19/docs/specs/man/java.html]</li> <li><b>The </b><b>java</b><b> Command, Release 18</b> [https://docs.oracle.com/en/java/javase/18/docs/specs/man/java.html]</li> <li><b>The </b><b>java</b><b> Command, Release 17</b> [https://docs.oracle.com/en/java/javase/17/docs/specs/man/java.html]</li> <li><b>The </b><b>java</b><b> Command, Release 16</b> [https://docs.oracle.com/en/java/javase/16/docs/specs/man/java.html]</li> <li><b>The </b><b>java</b><b> Command, Release 15</b> [https://docs.oracle.com/en/java/javase/15/docs/specs/man/java.html]</li> <li><b>The </b><b>java</b><b> Command, Release 14</b> [https://docs.oracle.com/en/java/javase/14/docs/specs/man/java.html]</li> <li><b>The </b><b>java</b><b> Command, Release 13</b> [https://docs.oracle.com/en/java/javase/13/docs/specs/man/java.html]</li> <li><b>Java Platform, Standard Edition Tools Reference, Release 12</b> [https://docs.oracle.com/en/java/javase/12/tools/java.html#GUID-3B1CE181-CD30-4178-9602-230B800D4FAE]</li> <li><b>Java Platform, Standard Edition Tools Reference, Release 11</b> [https://docs.oracle.com/en/java/javase/11/tools/java.html#GUID-741FC470-AA3E-494A-8D2B-1B1FE4A990D1]</li> <li><b>Java Platform, Standard Edition Tools Reference, Release 10</b> [https://docs.oracle.com/javase/10/tools/java.htm#JSWOR624]</li> <li><b>Java Platform, Standard Edition Tools Reference, Release 9</b> [https://docs.oracle.com/javase/9/tools/java.htm#JSWOR624]</li> <li><b>Java Platform, Standard Edition Tools Reference, Release 8 for</b> <b>Oracle JDK on Windows</b> [https://docs.oracle.com/javase/8/docs/technotes/tools/windows/java.html#BGBCIEFC]</li> <li><b>Java Platform, Standard Edition Tools Reference, Release 8 for</b> <b>Oracle JDK on Solaris, Linux, and macOS</b> [https://docs.oracle.com/javase/8/docs/technotes/tools/unix/java.html#BGBCIEFC]</li>
</ul> <h2>JAVA COMMAND-LINE ARGUMENT FILES</h2>
<p>You can shorten or simplify the java command by using @ argument files to specify one or more text files that contain arguments, such as options and class names, which are passed to the java command. This let's you to create java commands of any length on any operating system.</p>
<p>In the command line, use the at sign (@) prefix to identify an argument file that contains java options and class names. When the java command encounters a file beginning with the at sign (@), it expands the contents of that file into an argument list just as they would be specified on the command line.</p>
<p>The java launcher expands the argument file contents until it encounters the --disable-@files option. You can use the --disable-@files option anywhere on the command line, including in an argument file, to stop @ argument files expansion.</p>
<p>The following items describe the syntax of java argument files:</p>
<ul> <li>The argument file must contain only ASCII characters or characters in system default encoding that's ASCII friendly, such as UTF-8.</li> <li>The argument file size must not exceed MAXINT (2,147,483,647) bytes.</li> <li>The launcher doesn't expand wildcards that are present within an argument file. That means an asterisk (*) is passed on as-is to the starting VM. For example *.java stays *.java and is not expanded to Foo.java Bar.java ..., as would happen with some command line shells.</li> <li>Use white space or new line characters to separate arguments included in the file.</li> <li>White space includes a white space character, \t, \n, \r, and \f.</li>
</ul> <p>For example, it is possible to have a path with a space, such as c:\Program Files that can be specified as either &quot;c:\\Program Files&quot; or, to avoid an escape, c:\Program&quot; &quot;Files.</p> <ul> <li>Any option that contains spaces, such as a path component, must be within quotation marks using quotation ('&quot;') characters in its entirety.</li> <li>A string within quotation marks may contain the characters \n, \r, \t, and \f. They are converted to their respective ASCII codes.</li> <li>If a file name contains embedded spaces, then put the whole file name in double quotation marks.</li> <li>File names in an argument file are relative to the current directory, not to the location of the argument file.</li> <li>Use the number sign # in the argument file to identify comments. All characters following the # are ignored until the end of line.</li> <li>Additional at sign @ prefixes to @ prefixed options act as an escape, (the first @ is removed and the rest of the arguments are presented to the launcher literally).</li> <li>Lines may be continued using the continuation character (\) at the end-of-line. The two lines are concatenated with the leading white spaces trimmed. To prevent trimming the leading white spaces, a continuation character (\) may be placed at the first column.</li> <li>Because backslash (\) is an escape character, a backslash character must be escaped with another backslash character.</li> <li>Partial quote is allowed and is closed by an end-of-file.</li> <li>An open quote stops at end-of-line unless \ is the last character, which then joins the next line by removing all leading white space characters.</li> <li>Use of the at sign (@) to recursively interpret files isn't supported.</li>
</ul> <h3>Example of Open or Partial Quotes in an Argument File</h3>
<p>In the argument file,</p>
<dl> 
 
<dd> <pre>-cp &quot;lib/
cool/
app/
jars
    </pre> </dd>
</dl>
<p>this is interpreted as:</p> <p>-cp lib/cool/app/jars</p> <h3>Example of a Backslash Character Escaped with Another Backslash Character in an Argument File</h3>
<p>To output the following:</p> <p>-cp c:\Program Files (x86)\Java\jre\lib\ext;c:\Program Files\Java\jre9\lib\ext</p> <p>The backslash character must be specified in the argument file as:</p> <p>-cp &quot;c:\\Program Files (x86)\\Java\\jre\\lib\\ext;c:\\Program Files\\Java\\jre9\\lib\\ext&quot;</p> <h3>Example of an EOL Escape Used to Force Concatenation of Lines in an Argument File</h3>
<p>In the argument file,</p>
<dl> 
 
<dd> <pre>-cp &quot;/lib/cool app/jars:\
    /lib/another app/jars&quot;
    </pre> </dd>
</dl>
<p>This is interpreted as:</p> <p>-cp /lib/cool app/jars:/lib/another app/jars</p> <h3>Example of Line Continuation with Leading Spaces in an Argument File</h3>
<p>In the argument file,</p>
<dl> 
 
<dd> <pre>-cp &quot;/lib/cool\
\app/jars&quot;
    </pre> </dd>
</dl>
<p>This is interpreted as:</p>
<p>-cp /lib/cool app/jars</p> <h3>Examples of Using Single Argument File</h3>
<p>You can use a single argument file, such as myargumentfile in the following example, to hold all required java arguments:</p> <p>java @myargumentfile</p> <h3>Examples of Using Argument Files with Paths</h3>
<p>You can include relative paths in argument files; however, they're relative to the current working directory and not to the paths of the argument files themselves. In the following example, path1/options and path2/options represent argument files with different paths. Any relative paths that they contain are relative to the current working directory and not to the argument files:</p> <p>java @path1/options @path2/classes</p> <h2>CODE HEAP STATE ANALYTICS</h2> <h3>Overview</h3>
<p>There are occasions when having insight into the current state of the JVM code heap would be helpful to answer questions such as:</p>
<ul> <li>Why was the JIT turned off and then on again and again?</li> <li>Where has all the code heap space gone?</li> <li>Why is the method sweeper not working effectively?</li>
</ul>
<p>To provide this insight, a code heap state analytics feature has been implemented that enables on-the-fly analysis of the code heap. The analytics process is divided into two parts. The first part examines the entire code heap and aggregates all information that is believed to be useful or important. The second part consists of several independent steps that print the collected information with an emphasis on different aspects of the data. Data collection and printing are done on an &quot;on request&quot; basis.</p> <h3>Syntax</h3>
<p>Requests for real-time, on-the-fly analysis can be issued with the following command:</p> <p>jcmd <i>pid</i> Compiler.CodeHeap_Analytics [<i>function</i>] [<i>granularity</i>]</p> <p>If you are only interested in how the code heap looks like after running a sample workload, you can use the command line option:</p> <p>-Xlog:codecache=Trace</p> <p>To see the code heap state when a &quot;CodeCache full&quot; condition exists, start the VM with the command line option:</p> <p>-Xlog:codecache=Debug</p> <p>See <b>CodeHeap State Analytics (OpenJDK)</b> [https://bugs.openjdk.org/secure/attachment/75649/JVM_CodeHeap_StateAnalytics_V2.pdf] for a detailed description of the code heap state analytics feature, the supported functions, and the granularity options.</p> <h2>ENABLE LOGGING WITH THE JVM UNIFIED LOGGING FRAMEWORK</h2>
<p>You use the -Xlog option to configure or enable logging with the Java Virtual Machine (JVM) unified logging framework.</p> <h3>Synopsis</h3> <p>-Xlog[:[<i>what</i>][:[<i>output</i>][:[<i>decorators</i>][:<i>output-options</i>[,...]]]]]</p>
<p>-Xlog:<i>directive</i></p> <dl> 
<dt><i>what</i></dt> 
<dd>Specifies a combination of tags and levels of the form <i>tag1</i>[+<i>tag2</i>...][*][=<i>level</i>][,...]. Unless the wildcard (*) is specified, only log messages tagged with exactly the tags specified are matched. See <b>-Xlog Tags and Levels</b>.</dd> 
<dt><i>output</i></dt> 
<dd>Sets the type of output. Omitting the <i>output</i> type defaults to stdout. See <b>-Xlog Output</b>.</dd> 
<dt><i>decorators</i></dt> 
<dd>Configures the output to use a custom set of decorators. Omitting <i>decorators</i> defaults to uptime, level, and tags. See <b>Decorations</b>.</dd> 
<dt><i>output-options</i></dt> 
<dd>Sets the -Xlog logging output options.</dd> 
<dt><i>directive</i></dt> 
<dd>A global option or subcommand: help, disable, async</dd>
</dl> <h3>Description</h3>
<p>The Java Virtual Machine (JVM) unified logging framework provides a common logging system for all components of the JVM. GC logging for the JVM has been changed to use the new logging framework. The mapping of old GC flags to the corresponding new Xlog configuration is described in <b>Convert GC Logging Flags to Xlog</b>. In addition, runtime logging has also been changed to use the JVM unified logging framework. The mapping of legacy runtime logging flags to the corresponding new Xlog configuration is described in <b>Convert Runtime Logging Flags to</b> <b>Xlog</b>.</p>
<p>The following provides quick reference to the -Xlog command and syntax for options:</p>
<dl> 
<dt>-Xlog</dt> 
<dd>Enables JVM logging on an info level.</dd> 
<dt>-Xlog:help</dt> 
<dd>Prints -Xlog usage syntax and available tags, levels, and decorators along with example command lines with explanations.</dd> 
<dt>-Xlog:disable</dt> 
<dd>Turns off all logging and clears all configuration of the logging framework including the default configuration for warnings and errors.</dd> 
<dt>-Xlog[:<i>option</i>]</dt> 
<dd>Applies multiple arguments in the order that they appear on the command line. Multiple -Xlog arguments for the same output override each other in their given order.</dd>
</dl>
<p>The <i>option</i> is set as:</p>
<p>[<i>tag-selection</i>][:[<i>output</i>][:[<i>decorators</i>][:<i>output-options</i>]]]</p>
<p>Omitting the <i>tag-selection</i> defaults to a tag-set of all and a level of info.</p>
<p><i>tag</i>[+...] all</p>
<p>The all tag is a meta tag consisting of all tag-sets available. The asterisk * in a tag set definition denotes a wildcard tag match. Matching with a wildcard selects all tag sets that contain <i>at</i> <i>least</i> the specified tags. Without the wildcard, only exact matches of the specified tag sets are selected. <i>output-options</i> is</p>
<p>filecount=<i>file-count</i> filesize=<i>file</i> <i>size with optional K, M or G suffix</i> foldmultilines=<i>&lt;true|false&gt;</i></p>
<p>When foldmultilines is true, a log event that consists of multiple lines will be folded into a single line by replacing newline characters with the sequence '\' and 'n' in the output. Existing single backslash characters will also be replaced with a sequence of two backslashes so that the conversion can be reversed. This option is safe to use with UTF-8 character encodings, but other encodings may not work. For example, it may incorrectly convert multi-byte sequences in Shift JIS and BIG5.</p> <h3>Default Configuration</h3>
<p>When the -Xlog option and nothing else is specified on the command line, the default configuration is used. The default configuration logs all messages with a level that matches either warning or error regardless of what tags the message is associated with. The default configuration is equivalent to entering the following on the command line:</p> <p>-Xlog:all=warning:stdout:uptime,level,tags</p> <h3>Controlling Logging at Runtime</h3>
<p>Logging can also be controlled at run time through Diagnostic Commands (with the <b>jcmd</b> utility). Everything that can be specified on the command line can also be specified dynamically with the VM.log command. As the diagnostic commands are automatically exposed as MBeans, you can use JMX to change logging configuration at run time.</p> <h3>-Xlog Tags and Levels</h3>
<p>Each log message has a level and a tag set associated with it. The level of the message corresponds to its details, and the tag set corresponds to what the message contains or which JVM component it involves (such as, gc, jit, or os). Mapping GC flags to the Xlog configuration is described in <b>Convert</b> <b>GC Logging Flags to Xlog</b>. Mapping legacy runtime logging flags to the corresponding Xlog configuration is described in <b>Convert Runtime Logging Flags to</b> <b>Xlog</b>.</p>
<p><b>Available log levels:</b></p>
<ul> <li>off</li> <li>trace</li> <li>debug</li> <li>info</li> <li>warning</li> <li>error</li>
</ul>
<p><b>Available log tags:</b></p>
<p>There are literally dozens of log tags, which in the right combinations, will enable a range of logging output. The full set of available log tags can be seen using -Xlog:help. Specifying all instead of a tag combination matches all tag combinations.</p> <h3>-Xlog Output</h3>
<p>The -Xlog option supports the following types of outputs:</p>
<ul> <li>stdout --- Sends output to stdout</li> <li>stderr --- Sends output to stderr</li> <li>file=<i>filename</i> --- Sends output to text file(s).</li>
</ul>
<p>When using file=<i>filename</i>, specifying %p, %t and/or %hn in the file name expands to the JVM's PID, startup timestamp and host name, respectively. You can also configure text files to handle file rotation based on file size and a number of files to rotate. For example, to rotate the log file every 10 MB and keep 5 files in rotation, specify the options filesize=10M, filecount=5. The target size of the files isn't guaranteed to be exact, it's just an approximate value. Files are rotated by default with up to 5 rotated files of target size 20 MB, unless configured otherwise. Specifying filecount=0 means that the log file shouldn't be rotated. There's a possibility of the pre-existing log file getting overwritten.</p> <h3>-Xlog Output Mode</h3>
<p>By default logging messages are output synchronously - each log message is written to the designated output when the logging call is made. You can instead use asynchronous logging mode by specifying:</p>
<dl> 
<dt>-Xlog:async[:[stall|drop]]</dt> 

<dd> <pre>Write all logging asynchronously.
    </pre> </dd></dl>
<p>In asynchronous logging mode, log sites enqueue all logging messages to an intermediate buffer and a standalone thread is responsible for flushing them to the corresponding outputs. The intermediate buffer is bounded. On buffer exhaustion the enqueuing message is either discarded (async:drop), or logging threads are stalled until the flushing thread catches up (async:stall). If no specific mode is chosen, then async:drop is chosen by default. Log entry write operations are guaranteed to be non-blocking in the async:drop case.</p>
<p>The option -XX:AsyncLogBufferSize=N specifies the memory budget in bytes for the intermediate buffer. The default value should be big enough to cater for most cases. Users can provide a custom value to trade memory overhead for log accuracy if they need to.</p> <h3>Decorations</h3>
<p>Logging messages are decorated with information about the message. You can configure each output to use a custom set of decorators. The order of the output is always the same as listed in the table. You can configure the decorations to be used at run time. Decorations are prepended to the log message. For example:</p>
<dl> 
 
<dd> <pre>[6.567s][info][gc,old] Old collection complete
    </pre> </dd>
</dl>
<p>Omitting decorators defaults to uptime, level, and tags. The none decorator is special and is used to turn off all decorations.</p>
<p>time (t), utctime (utc), uptime (u), timemillis (tm), uptimemillis (um), timenanos (tn), uptimenanos (un), hostname (hn), pid (p), tid (ti), level (l), tags (tg) decorators can also be specified as none for no decoration.</p>
<p>Logging Messages Decorations</p>
<table> <tr style="border-bottom-style: solid;"> <td>Decorations</td> <td>Description</td> </tr> <tr> <td>time or t</td> <td>Current time and date in ISO-8601 format.</td> </tr> <tr> <td>utctime or utc</td> <td>Universal Time Coordinated or Coordinated Universal Time.</td> </tr> <tr> <td>uptime or u</td> <td>Time since the start of the JVM in seconds and milliseconds. For example, 6.567s.</td> </tr> <tr> <td>timemillis or tm</td> <td>The same value as generated by System.currentTimeMillis()</td> </tr> <tr> <td>uptimemillis or um</td> <td>Milliseconds since the JVM started.</td> </tr> <tr> <td>timenanos or tn</td> <td>The same value generated by System.nanoTime().</td> </tr> <tr> <td>uptimenanos or un</td> <td>Nanoseconds since the JVM started.</td> </tr> <tr> <td>hostname or hn</td> <td>The host name.</td> </tr> <tr> <td>pid or p</td> <td>The process identifier.</td> </tr> <tr> <td>tid or ti</td> <td>The thread identifier.</td> </tr> <tr> <td>level or l</td> <td>The level associated with the log message.</td> </tr> <tr> <td>tags or tg</td> <td>The tag-set associated with the log message.</td> </tr>
</table> <h3>Convert GC Logging Flags to Xlog</h3>
<p>Legacy GC Logging Flags to Xlog Configuration Mapping</p>
<table> <tr style="border-bottom-style: solid;"> <td>Legacy Garbage Collection (GC) Flag</td> <td>Xlog Configuration</td> <td>Comment</td> </tr> <tr> <td>G1PrintHeapRegions</td> <td>-Xlog:gc+region=trace</td> <td>Not Applicable</td> </tr> <tr> <td>GCLogFileSize</td> <td>No configuration available</td> <td>Log rotation is handled by the framework.</td> </tr> <tr> <td>NumberOfGCLogFiles</td> <td>Not Applicable</td> <td>Log rotation is handled by the framework.</td> </tr> <tr> <td>PrintAdaptiveSizePolicy</td> <td>-Xlog:gc+ergo*=<i>level</i></td> <td>Use a <i>level</i> of debug for most of the information, or a <i>level</i> of trace for all of what was logged for PrintAdaptiveSizePolicy.</td> </tr> <tr> <td>PrintGC</td> <td>-Xlog:gc</td> <td>Not Applicable</td> </tr> <tr> <td>PrintGCApplicationConcurrentTime</td> <td>-Xlog:safepoint</td> <td>Note that PrintGCApplicationConcurrentTime and PrintGCApplicationStoppedTime are logged on the same tag and aren't separated in the new logging.</td> </tr> <tr> <td>PrintGCApplicationStoppedTime</td> <td>-Xlog:safepoint</td> <td>Note that PrintGCApplicationConcurrentTime and PrintGCApplicationStoppedTime are logged on the same tag and not separated in the new logging.</td> </tr> <tr> <td>PrintGCCause</td> <td>Not Applicable</td> <td>GC cause is now always logged.</td> </tr> <tr> <td>PrintGCDateStamps</td> <td>Not Applicable</td> <td>Date stamps are logged by the framework.</td> </tr> <tr> <td>PrintGCDetails</td> <td>-Xlog:gc*</td> <td>Not Applicable</td> </tr> <tr> <td>PrintGCID</td> <td>Not Applicable</td> <td>GC ID is now always logged.</td> </tr> <tr> <td>PrintGCTaskTimeStamps</td> <td>-Xlog:gc+task*=debug</td> <td>Not Applicable</td> </tr> <tr> <td>PrintGCTimeStamps</td> <td>Not Applicable</td> <td>Time stamps are logged by the framework.</td> </tr> <tr> <td>PrintHeapAtGC</td> <td>-Xlog:gc+heap=trace</td> <td>Not Applicable</td> </tr> <tr> <td>PrintReferenceGC</td> <td>-Xlog:gc+ref*=debug</td> <td>Note that in the old logging, PrintReferenceGC had an effect only if PrintGCDetails was also enabled.</td> </tr> <tr> <td>PrintStringDeduplicationStatistics</td> <td>`-Xlog:gc+stringdedup*=debug</td> <td>` Not Applicable</td> </tr> <tr> <td>PrintTenuringDistribution</td> <td>-Xlog:gc+age*=<i>level</i></td> <td>Use a <i>level</i> of debug for the most relevant information, or a <i>level</i> of trace for all of what was logged for PrintTenuringDistribution.</td> </tr> <tr> <td>UseGCLogFileRotation</td> <td>Not Applicable</td> <td>What was logged for PrintTenuringDistribution.</td> </tr>
</table> <h3>Convert Runtime Logging Flags to Xlog</h3>
<p>These legacy flags are no longer recognized and will cause an error if used directly. Use their unified logging equivalent instead.</p>
<p>Runtime Logging Flags to Xlog Configuration Mapping</p>
<table> <tr style="border-bottom-style: solid;"> <td>Legacy Runtime Flag</td> <td>Xlog Configuration</td> <td>Comment</td> </tr> <tr> <td>TraceExceptions</td> <td>-Xlog:exceptions=info</td> <td>Not Applicable</td> </tr> <tr> <td>TraceClassLoading</td> <td>-Xlog:class+load=<i>level</i></td> <td>Use <i>level</i>=info for regular information, or <i>level</i>=debug for additional information. In Unified Logging syntax, -verbose:class equals -Xlog:class+load=info,class+unload=info.</td> </tr> <tr> <td>TraceClassLoadingPreorder</td> <td>-Xlog:class+preorder=debug</td> <td>Not Applicable</td> </tr> <tr> <td>TraceClassUnloading</td> <td>-Xlog:class+unload=<i>level</i></td> <td>Use <i>level</i>=info for regular information, or <i>level</i>=trace for additional information. In Unified Logging syntax, -verbose:class equals -Xlog:class+load=info,class+unload=info.</td> </tr> <tr> <td>VerboseVerification</td> <td>-Xlog:verification=info</td> <td>Not Applicable</td> </tr> <tr> <td>TraceClassPaths</td> <td>-Xlog:class+path=info</td> <td>Not Applicable</td> </tr> <tr> <td>TraceClassResolution</td> <td>-Xlog:class+resolve=debug</td> <td>Not Applicable</td> </tr> <tr> <td>TraceClassInitialization</td> <td>-Xlog:class+init=info</td> <td>Not Applicable</td> </tr> <tr> <td>TraceLoaderConstraints</td> <td>-Xlog:class+loader+constraints=info</td> <td>Not Applicable</td> </tr> <tr> <td>TraceClassLoaderData</td> <td>-Xlog:class+loader+data=<i>level</i></td> <td>Use <i>level</i>=debug for regular information or <i>level</i>=trace for additional information.</td> </tr> <tr> <td>TraceSafepointCleanupTime</td> <td>-Xlog:safepoint+cleanup=info</td> <td>Not Applicable</td> </tr> <tr> <td>TraceSafepoint</td> <td>-Xlog:safepoint=debug</td> <td>Not Applicable</td> </tr> <tr> <td>TraceMonitorInflation</td> <td>-Xlog:monitorinflation=debug</td> <td>Not Applicable</td> </tr> <tr> <td>TraceRedefineClasses</td> <td>-Xlog:redefine+class*=<i>level</i></td> <td><i>level</i>=info, debug, and trace provide increasing amounts of information.</td> </tr>
</table> <h3>-Xlog Usage Examples</h3>
<p>The following are -Xlog examples.</p>
<dl> 
<dt>-Xlog</dt> 
<dd>Logs all messages by using the info level to stdout with uptime, levels, and tags decorations. This is equivalent to using:</dd>
</dl> <p>-Xlog:all=info:stdout:uptime,levels,tags</p> <dl> 
<dt>-Xlog:gc</dt> 
<dd>Logs messages tagged with the gc tag using info level to stdout. The default configuration for all other messages at level warning is in effect.</dd> 
<dt>-Xlog:gc,safepoint</dt> 
<dd>Logs messages tagged either with the gc or safepoint tags, both using the info level, to stdout, with default decorations. Messages tagged with both gc and safepoint won't be logged.</dd> 
<dt>-Xlog:gc+ref=debug</dt> 
<dd>Logs messages tagged with both gc and ref tags, using the debug level to stdout, with default decorations. Messages tagged only with one of the two tags won't be logged.</dd> 
<dt>-Xlog:gc=debug:file=gc.txt:none</dt> 
<dd>Logs messages tagged with the gc tag using the debug level to a file called gc.txt with no decorations. The default configuration for all other messages at level warning is still in effect.</dd> 
<dt>-Xlog:gc=trace:file=gctrace.txt:uptimemillis,pid:filecount=5,filesize=1024</dt> 
<dd>Logs messages tagged with the gc tag using the trace level to a rotating file set with 5 files with size 1 MB with the base name gctrace.txt and uses decorations uptimemillis and pid.</dd>
</dl>
<p>The default configuration for all other messages at level warning is still in effect.</p>
<dl> 
<dt>-Xlog:gc::uptime,tid</dt> 
<dd>Logs messages tagged with the gc tag using the default 'info' level to default the output stdout and uses decorations uptime and tid. The default configuration for all other messages at level warning is still in effect.</dd> 
<dt>-Xlog:gc*=info,safepoint*=off</dt> 
<dd>Logs messages tagged with at least gc using the info level, but turns off logging of messages tagged with safepoint. Messages tagged with both gc and safepoint won't be logged.</dd> 
<dt>-Xlog:disable -Xlog:safepoint=trace:safepointtrace.txt</dt> 
<dd>Turns off all logging, including warnings and errors, and then enables messages tagged with safepointusing tracelevel to the file safepointtrace.txt. The default configuration doesn't apply, because the command line started with -Xlog:disable.</dd>
</dl> <h3>Complex -Xlog Usage Examples</h3>
<p>The following describes a few complex examples of using the -Xlog option.</p>
<dl> 
<dt>-Xlog:gc+class*=debug</dt> 
<dd>Logs messages tagged with at least gc and class tags using the debug level to stdout. The default configuration for all other messages at the level warning is still in effect</dd> 
<dt>-Xlog:gc+meta*=trace,class*=off:file=gcmetatrace.txt</dt> 
<dd>Logs messages tagged with at least the gc and meta tags using the trace level to the file metatrace.txt but turns off all messages tagged with class. Messages tagged with gc, meta, and class aren't be logged as class* is set to off. The default configuration for all other messages at level warning is in effect except for those that include class.</dd> 
<dt>-Xlog:gc+meta=trace</dt> 
<dd>Logs messages tagged with exactly the gc and meta tags using the trace level to stdout. The default configuration for all other messages at level warning is still be in effect.</dd> 
<dt>-Xlog:gc+class+heap*=debug,meta*=warning,threads*=off</dt> 
<dd>Logs messages tagged with at least gc, class, and heap tags using the trace level to stdout but only log messages tagged with meta with level. The default configuration for all other messages at the level warning is in effect except for those that include threads.</dd>
</dl> <h2>VALIDATE JAVA VIRTUAL MACHINE FLAG ARGUMENTS</h2>
<p>You use values provided to all Java Virtual Machine (JVM) command-line flags for validation and, if the input value is invalid or out-of-range, then an appropriate error message is displayed.</p>
<p>Whether they're set ergonomically, in a command line, by an input tool, or through the APIs (for example, classes contained in the package java.lang.management) the values provided to all Java Virtual Machine (JVM) command-line flags are validated. Ergonomics are described in Java Platform, Standard Edition HotSpot Virtual Machine Garbage Collection Tuning Guide.</p>
<p>Range and constraints are validated either when all flags have their values set during JVM initialization or a flag's value is changed during runtime (for example using the jcmd tool). The JVM is terminated if a value violates either the range or constraint check and an appropriate error message is printed on the error stream.</p>
<p>For example, if a flag violates a range or a constraint check, then the JVM exits with an error:</p>
<dl> 
 
<dd> <pre>java -XX:AllocatePrefetchStyle=5 -version
intx AllocatePrefetchStyle=5 is outside the allowed range [ 0 ... 3 ]
Improperly specified VM option 'AllocatePrefetchStyle=5'
Error: Could not create the Java Virtual Machine.
Error: A fatal exception has occurred. Program will exit.
    </pre> </dd>
</dl>
<p>The flag -XX:+PrintFlagsRanges prints the range of all the flags. This flag allows automatic testing of the flags by the values provided by the ranges. For the flags that have the ranges specified, the type, name, and the actual range is printed in the output.</p>
<p>For example,</p>
<dl> 
 
<dd> <pre>intx   ThreadStackSize [ 0 ... 9007199254740987 ] {pd product}
    </pre> </dd>
</dl>
<p>For the flags that don't have the range specified, the values aren't displayed in the print out. For example:</p>
<dl> 
 
<dd> <pre>size_t NewSize         [   ...                  ] {product}
    </pre> </dd>
</dl>
<p>This helps to identify the flags that need to be implemented. The automatic testing framework can skip those flags that don't have values and aren't implemented.</p> <h2>LARGE PAGES</h2>
<p>You use large pages, also known as huge pages, as memory pages that are significantly larger than the standard memory page size (which varies depending on the processor and operating system). Large pages optimize processor Translation-Lookaside Buffers.</p>
<p>A Translation-Lookaside Buffer (TLB) is a page translation cache that holds the most-recently used virtual-to-physical address translations. A TLB is a scarce system resource. A TLB miss can be costly because the processor must then read from the hierarchical page table, which may require multiple memory accesses. By using a larger memory page size, a single TLB entry can represent a larger memory range. This results in less pressure on a TLB, and memory-intensive applications may have better performance.</p>
<p>However, using large pages can negatively affect system performance. For example, when a large amount of memory is pinned by an application, it may create a shortage of regular memory and cause excessive paging in other applications and slow down the entire system. Also, a system that has been up for a long time could produce excessive fragmentation, which could make it impossible to reserve enough large page memory. When this happens, either the OS or JVM reverts to using regular pages.</p>
<p>Linux and Windows support large pages.</p> <h3>Large Pages Support for Linux</h3>
<p>Linux supports large pages since version 2.6. To check if your environment supports large pages, try the following:</p>
<dl> 
 
<dd> <pre># cat /proc/meminfo | grep Huge
HugePages_Total: 0
HugePages_Free: 0
...
Hugepagesize: 2048 kB
    </pre> </dd>
</dl>
<p>If the output contains items prefixed with &quot;Huge&quot;, then your system supports large pages. The values may vary depending on environment. The Hugepagesize field shows the default large page size in your environment, and the other fields show details for large pages of this size. Newer kernels have support for multiple large page sizes. To list the supported page sizes, run this:</p>
<dl> 
 
<dd> <pre># ls /sys/kernel/mm/hugepages/
hugepages-1048576kB  hugepages-2048kB
    </pre> </dd>
</dl>
<p>The above environment supports 2 MB and 1 GB large pages, but they need to be configured so that the JVM can use them. When using large pages and not enabling transparent huge pages (option -XX:+UseTransparentHugePages), the number of large pages must be pre-allocated. For example, to enable 8 GB of memory to be backed by 2 MB large pages, login as root and run:</p> <p># echo 4096 &gt; /sys/kernel/mm/hugepages/hugepages-2048kB/nr_hugepages</p> <p>It is always recommended to check the value of nr_hugepages after the request to make sure the kernel was able to allocate the requested number of large pages.</p> <p><b>Note:</b> The values contained in /proc and /sys reset after you reboot your system, so may want to set them in an initialization script (for example, rc.local or sysctl.conf).</p> <p>If you configure the OS kernel parameters to enable use of large pages, the Java processes may allocate large pages for the Java heap as well as other internal areas, for example:</p>
<ul> <li>Code cache</li> <li>Marking bitmaps</li>
</ul>
<p>Consequently, if you configure the nr_hugepages parameter to the size of the Java heap, then the JVM can still fail to allocate the heap using large pages because other areas such as the code cache might already have used some of the configured large pages.</p> <h3>Large Pages Support for Windows</h3>
<p>To use large pages support on Windows, the administrator must first assign additional privileges to the user who is running the application:</p>
<dl> 
<dt>1.</dt> 
<dd>Select <b>Control Panel</b>, <b>Administrative Tools</b>, and then <b>Local Security Policy</b>.</dd> 
<dt>2.</dt> 
<dd>Select <b>Local Policies</b> and then <b>User Rights</b> <b>Assignment</b>.</dd> 
<dt>3.</dt> 
<dd>Double-click <b>Lock pages in memory</b>, then add users and/or groups.</dd> 
<dt>4.</dt> 
<dd>Reboot your system.</dd>
</dl>
<p>Note that these steps are required even if it's the administrator who's running the application, because administrators by default don't have the privilege to lock pages in memory.</p> <h2>APPLICATION CLASS DATA SHARING</h2>
<p>Application Class Data Sharing (AppCDS) stores classes used by your applications in an archive file. Since these classes are stored in a format that can be loaded very quickly (compared to classes stored in a JAR file), AppCDS can improve the start-up time of your applications. In addition, AppCDS can reduce the runtime memory footprint by sharing parts of these classes across multiple processes.</p>
<p>Classes in the CDS archive are stored in an optimized format that's about 2 to 5 times larger than classes stored in JAR files or the JDK runtime image. Therefore, it's a good idea to archive only those classes that are actually used by your application. These usually are just a small portion of all available classes. For example, your application may use only a few APIs provided by a large library.</p> <h3>Using CDS Archives</h3>
<p>By default, in most JDK distributions, unless -Xshare:off is specified, the JVM starts up with a default CDS archive, which is usually located in JAVA_HOME/lib/server/classes.jsa (or JAVA_HOME\bin\server\classes.jsa on Windows). This archive contains about 1300 core library classes that are used by most applications.</p>
<p>To use CDS for the exact set of classes used by your application, you can use the -XX:SharedArchiveFile option, which has the general form:</p> <p>-XX:SharedArchiveFile=&lt;static_archive&gt;:&lt;dynamic_archive&gt;</p> <ul> <li>The &lt;static_archive&gt; overrides the default CDS archive.</li> <li>The &lt;dynamic_archive&gt; provides additional classes that can be loaded on top of those in the &lt;static_archive&gt;.</li> <li>On Windows, the above path delimiter : should be replaced with ;</li>
</ul>
<p>The names &quot;static&quot; and &quot;dynamic&quot; are used for historical reasons. The dynamic archive, while still useful, supports fewer optimizations than available for the static CDS archive. If the full set of CDS/AOT optimizations are desired, consider using the AOT cache described below.</p>
<p>The JVM can use up to two archives. To use only a single &lt;static_archive&gt;, you can omit the &lt;dynamic_archive&gt; portion:</p> <p>-XX:SharedArchiveFile=&lt;static_archive&gt;</p> <p>For convenience, the &lt;dynamic_archive&gt; records the location of the &lt;static_archive&gt;. Therefore, you can omit the &lt;static_archive&gt; by saying only:</p> <p>-XX:SharedArchiveFile=&lt;dynamic_archive&gt;</p> <h3>Manually Creating CDS Archives</h3>
<p>CDS archives can be created manually using several methods:</p>
<ul> <li>-Xshare:dump</li> <li>-XX:ArchiveClassesAtExit</li> <li>jcmd VM.cds</li>
</ul>
<p>One common operation in all these methods is a &quot;trial run&quot;, where you run the application once to determine the classes that should be stored in the archive.</p> <h3>Creating a Static CDS Archive File with -Xshare:dump</h3>
<p>The following steps create a static CDS archive file that contains all the classes used by the test.Hello application.</p>
<dl> 
<dt>1.</dt> 
<dd>Create a list of all classes used by the test.Hello application. The following command creates a file named hello.classlist that contains a list of all classes used by this application:</dd>
</dl> <p>java -Xshare:off -XX:DumpLoadedClassList=hello.classlist -cp hello.jar test.Hello</p> <p>The classpath specified by the -cp parameter must contain only JAR files.</p> <dl> 
<dt>2.</dt> 
<dd>Create a static archive, named hello.jsa, that contains all the classes in hello.classlist:</dd>
</dl> <p>java -Xshare:dump -XX:SharedArchiveFile=hello.jsa -XX:SharedClassListFile=hello.classlist -cp hello.jar</p> <dl> 
<dt>3.</dt> 
<dd>Run the application test.Hello with the archive hello.jsa:</dd>
</dl> <p>java -XX:SharedArchiveFile=hello.jsa -cp hello.jar test.Hello</p> <dl> 
<dt>4.</dt> 
<dd><b>Optional</b> Verify that the test.Hello application is using the class contained in the hello.jsa shared archive:</dd>
</dl> <p>java -XX:SharedArchiveFile=hello.jsa -cp hello.jar -Xlog:class+load test.Hello</p> <p>The output of this command should contain the following text:</p> <p>[info][class,load] test.Hello source: shared objects file</p> <p>By default, when the -Xshare:dump option is used, the JVM runs in interpreter-only mode (as if the -Xint option were specified). This is required for generating deterministic output in the shared archive file. I.e., the exact same archive will be generated, bit-for-bit, every time you dump it. However, if deterministic output is not needed, and you have a large classlist, you can explicitly add -Xmixed to the command-line to enable the JIT compiler. This will speed up the archive creation.</p> <h3>Creating a Dynamic CDS Archive File with -XX:ArchiveClassesAtExit</h3>
<p>Advantages of dynamic CDS archives are:</p>
<ul> <li>They usually use less disk space, since they don't need to store the classes that are already in the static archive.</li> <li>They are created with one fewer step than the comparable static archive.</li>
</ul>
<p>The following steps create a dynamic CDS archive file that contains the classes that are used by the test.Hello application, excluding those that are already in the default CDS archive.</p>
<dl> 
<dt>1.</dt> 
<dd>Create a dynamic CDS archive, named hello.jsa, that contains all the classes in hello.jar loaded by the application test.Hello:</dd>
</dl> <p>java -XX:ArchiveClassesAtExit=hello.jsa -cp hello.jar Hello</p> <dl> 
<dt>2.</dt> 
<dd>Run the application test.Hello with the shared archive hello.jsa:</dd>
</dl> <p>java -XX:SharedArchiveFile=hello.jsa -cp hello.jar test.Hello</p> <dl> 
<dt>3.</dt> 
<dd><b>Optional</b> Repeat step 4 of the previous section to verify that the test.Hello application is using the class contained in the hello.jsa shared archive.</dd>
</dl>
<p>It's also possible to create a dynamic CDS archive with a non-default static CDS archive. E.g.,</p> <p>java -XX:SharedArchiveFile=base.jsa -XX:ArchiveClassesAtExit=hello.jsa -cp hello.jar Hello</p> <p>To run the application using this dynamic CDS archive:</p> <p>java -XX:SharedArchiveFile=base.jsa:hello.jsa -cp hello.jar Hello</p> <p>(On Windows, the above path delimiter : should be replaced with ;)</p>
<p>As mention above, the name of the static archive can be skipped:</p> <p>java -XX:SharedArchiveFile=hello.jsa -cp hello.jar Hello</p> <h3>Creating CDS Archive Files with jcmd</h3>
<p>The previous two sections require you to modify the application's start-up script in order to create a CDS archive. Sometimes this could be difficult, for example, if the application's class path is set up by complex routines.</p>
<p>The jcmd VM.cds command provides a less intrusive way for creating a CDS archive by connecting to a running JVM process. You can create either a static:</p> <p>jcmd &lt;pid&gt; VM.cds static_dump my_static_archive.jsa</p> <p>or a dynamic archive:</p> <p>jcmd &lt;pid&gt; VM.cds dynamic_dump my_dynamic_archive.jsa</p> <p>To use the resulting archive file in a subsequent run of the application without modifying the application's start-up script, you can use the following technique:</p> <p>env JAVA_TOOL_OPTIONS=-XX:SharedArchiveFile=my_static_archive.jsa bash app_start.sh</p> <p>Note: to use jcmd &lt;pid&gt; VM.cds dynamic_dump, the JVM process identified by &lt;pid&gt; must be started with -XX:+RecordDynamicDumpInfo, which can also be passed to the application start-up script with the same technique:</p> <p>env JAVA_TOOL_OPTIONS=-XX:+RecordDynamicDumpInfo bash app_start.sh</p> <h3>Creating Dynamic CDS Archive File with -XX:+AutoCreateSharedArchive</h3>
<p>-XX:+AutoCreateSharedArchive is a more convenient way of creating/using CDS archives. Unlike the methods of manual CDS archive creation described in the previous section, with -XX:+AutoCreateSharedArchive, it's no longer necessary to have a separate trial run. Instead, you can always run the application with the same command-line and enjoy the benefits of CDS automatically.</p> <p>java -XX:+AutoCreateSharedArchive -XX:SharedArchiveFile=hello.jsa -cp hello.jar Hello</p> <p>If the specified archive file exists and was created by the same version of the JDK, then it will be loaded as a dynamic archive; otherwise it is ignored at VM startup.</p>
<p>At VM exit, if the specified archive file does not exist, it will be created. If it exists but was created with a different (but post JDK 19) version of the JDK, then it will be replaced. In both cases the archive will be ready to be loaded the next time the JVM is launched with the same command line.</p>
<p>If the specified archive file exists but was created by a JDK version prior to JDK 19, then it will be ignored: neither loaded at startup, nor replaced at exit.</p>
<p>Developers should note that the contents of the CDS archive file are specific to each build of the JDK. Therefore, if you switch to a different JDK build, -XX:+AutoCreateSharedArchive will automatically recreate the archive to match the JDK. If you intend to use this feature with an existing archive, you should make sure that the archive is created by at least version 19 of the JDK.</p> <h3>Restrictions on Class Path and Module Path</h3>
<ul> <li>Neither the class path (-classpath and -Xbootclasspath/a) nor the module path (--module-path) can contain non-empty directories.</li> <li>Only modular JAR files are supported in --module-path. Exploded modules are not supported.</li> <li>The class path used at archive creation time must be the same as (or a prefix of) the class path used at run time. (There's no such requirement for the module path.)</li> <li>The CDS archive cannot be loaded if any JAR files in the class path or module path are modified after the archive is generated.</li>
</ul> <h3>Module related options</h3>
<p>The following module related options are supported by CDS: --module-path, --module, --add-modules, and --enable-native-access.</p>
<p>The values for these options (if specified), should be identical when creating and using the CDS archive. Otherwise, if there is a mismatch of any of these options, the CDS archive may be partially or completely disabled, leading to lower performance.</p>
<dl> 
<dt>•</dt> 
<dd>If the AOTClassLinking option (see below) <i>was</i> enabled during CDS archive creation, the CDS archive cannot be used, and the following error message is printed:</dd>
</dl> <p>CDS archive has aot-linked classes. It cannot be used when archived full module graph is not used</p> <dl> 
<dt>•</dt> 
<dd>If the AOTClassLinking option <i>was not</i> enabled during CDS archive creation, the CDS archive can be used, but the &quot;archived module graph&quot; feature will be disabled. This can lead to increased start-up time.</dd>
</dl>
<p>To diagnose problems with the AOT options, you can add -Xlog:aot to the application's VM arguments. For example, if --add-modules jdk.jconsole was specified during archive creation and --add-modules jdk.incubator.vector is specified during runtime, the following messages will be logged:</p>
<p>Mismatched values for property jdk.module.addmods</p>
<p>runtime jdk.incubator.vector dump time jdk.jconsole</p>
<p>subgraph jdk.internal.module.ArchivedBootLayer cannot be used because full module graph is disabled</p>
<p>If any of the VM options --upgrade-module-path, --patch-module or --limit-modules are specified, CDS is disabled. This means that the JVM will execute without loading any CDS archives. In addition, if you try to create a CDS archive with any of these 3 options specified, the JVM will report an error.</p> <h2>AHEAD-OF-TIME CACHE</h2>
<p>The JDK supports ahead-of-time (AOT) optimizations that can be performed before an application is executed. One example is Class Data Sharing (CDS), as described above, that parses classes ahead of time. AOT optimizations can improve the start-up and warm-up performance of Java applications.</p>
<p>The Ahead-of-Time Cache (AOT cache) is a container introduced in JDK 24 for storing artifacts produced by AOT optimizations. The AOT cache currently contains Java classes and heap objects. In future JDK releases, the AOT cache may contain additional artifacts, such as execution profiles and compiled methods.</p>
<p>An AOT cache is specific to a combination of the following:</p>
<ul> <li>A particular application (as expressed by -classpath, -jar, or --module-path.)</li> <li>A particular JDK release.</li> <li>A particular OS and CPU architecture.</li>
</ul>
<p>If any of the above changes, you must recreate the AOT cache.</p>
<p>The deployment of the AOT cache is divided into three phases:</p>
<ul> <li><b>Training:</b> We execute the application with a representative work-load to gather statistical data that tell us what artifacts should be included into the AOT cache. The data are saved in an <i>AOT Configuration</i> file.</li> <li><b>Assembly:</b> We use the AOT Configuration file to produce an AOT cache.</li> <li><b>Production:</b> We execute the application with the AOT cache for better start-up and warm-up performance.</li>
</ul>
<p>The AOT cache can be used with the following command-line options:</p>
<dl> 
<dt>-XX:AOTCache=<i>cachefile</i></dt> 
<dd>Specifies the location of the AOT cache. The standard extension for <i>cachefile</i> is .aot. This option cannot be used together with -XX:AOTCacheOutput.</dd>
</dl>
<p>This option is compatible with AOTMode settings of on, create, or auto (the default). The <i>cachefile</i> is read in AOT modes on and auto, and is ignored by mode off. The <i>cachefile</i> is written by AOT mode create. In that case, this option is equivalent to -XX:AOTCacheOutput=<i>cachefile</i>.</p>
<dl> 
<dt>-XX:AOTCacheOutput=<i>cachefile</i></dt> 
<dd>Specifies the location of the AOT cache to write. The standard extension for <i>cachefile</i> is .aot. This option cannot be used together with -XX:AOTCache.</dd>
</dl>
<p>This option is compatible with AOTMode settings of record, create, or auto (the default).</p>
<dl> 
<dt>-XX:AOTConfiguration=<i>configfile</i></dt> 
<dd>Specifies the AOT Configuration file for the JVM to write to or read from. The standard extension for <i>configfile</i> is .aotconfig.</dd>
</dl>
<p>This option is compatible with AOTMode settings of record, create, or auto (the default). The <i>configfile</i> is read by AOT mode create, and written by the other applicable modes. If the AOT mode is auto, then AOTCacheOutput must also be present.</p>
<dl> 
<dt>-XX:AOTMode=<i>mode</i></dt> 
<dd>Specifies the AOT Mode for this run. <i>mode</i> must be one of the following: auto, off, record, create, or on.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>auto: This AOT mode is the default, and takes effect if no -XX:AOTMode option is present. It automatically sets the AOT mode to record, on, or off, as follows:</dd>
</dl> <ul> <li>If -XX:AOTCacheOutput=<i>cachefile</i> is specified, the AOT mode is changed to record (a training run, with a subsequent create operation).</li> <li>Otherwise, if an AOT cache can be loaded, the AOT mode is changed to on (a production run).</li> <li>Otherwise, the AOT mode is changed to off (a production run with no AOT cache).</li>
</ul> <ul> <li>off: No AOT cache is used. Other AOT command line options are ignored.</li> <li>record: Execute the application in the training phase. At least one of -XX:AOTConfiguration=<i>configfile</i> and/or -XX:AOTCacheOutput=<i>cachefile</i> must be specified. If -XX:AOTConfiguration=<i>configfile</i> is specified, the JVM gathers statistical data and stores them into <i>configfile</i>. If -XX:AOTConfiguration=<i>configfile</i> is not specified, the JVM uses a temporary file name, which may be the string AOTCacheOutput+&quot;.config&quot;, or else a fresh implementation-dependent temporary file name. If -XX:AOTCacheOutput=<i>cachefile</i> is specified, a second JVM process is launched to perform the Assembly phase to write the optimization artifacts into <i>cachefile</i>.</li>
</ul> <p>Extra JVM options can be passed to the second JVM process using the environment variable JDK_AOT_VM_OPTIONS, with the same format as the environment variable JAVA_TOOL_OPTIONS, which is <b>defined by JVMTI</b> [https://docs.oracle.com/en/java/javase/24/docs/specs/jvmti.html#tooloptions].</p> <ul> <li>create: Perform the Assembly phase. -XX:AOTConfiguration=<i>configfile</i> must be specified. The JVM reads history and statistics from <i>configfile</i> and writes the optimization artifacts into <i>cachefile</i>. Note that the application itself is not executed in this phase.</li> <li>on: Execute the application in the Production phase. If -XX:AOTCache=<i>cachefile</i> is specified, the JVM tries to load <i>cachefile</i> as the AOT cache. Otherwise, the JVM tries to load a <i>default CDS archive</i> from the JDK installation directory as the AOT cache.</li>
</ul> <p>The loading of an AOT cache can fail for a number of reasons:</p>
<ul> <li>You are trying to use the AOT cache with an incompatible application, JDK release, or OS/CPU.</li> <li>The specified <i>cachefile</i> does not exist or is not accessible.</li> <li>Incompatible JVM options are used (for example, certain JVMTI options).</li>
</ul> <p>Since the AOT cache is an optimization feature, there's no guarantee that it will be compatible with all possible JVM options. See <b>JEP 483</b> [https://openjdk.org/jeps/483], section <b>Consistency of training and subsequent runs</b> for a representative list of scenarios that may be incompatible with the AOT cache.</p>
<p>These scenarios usually involve arbitrary modification of classes for diagnostic purposes and are typically not relevant for production environments.</p> <p>When the AOT cache fails to load:</p>
<ul> <li>If AOTMode was originally auto, the JVM will continue execution without using the AOT cache. This is the recommended mode for production environments, especially when you may not have complete control of the command-line (e.g., your application's launch script may allow users to inject options to the command-line). This allows your application to function correctly, although sometimes it may not benefit from the AOT cache.</li> <li>If AOTMode is on, the JVM will print an error message and exit immediately. This mode should be used only as a &quot;fail-fast&quot; debugging aid to check if your command-line options are compatible with the AOT cache. An alternative is to run your application with -XX:AOTMode=auto -Xlog:aot to see if the AOT cache can be used or not.</li>
</ul> <dl> 
<dt>-XX:+AOTClassLinking</dt> 
<dd>If this option is enabled, the JVM will perform more advanced optimizations (such as ahead-of-time resolution of invokedynamic instructions) when creating the AOT cache. As a result, the application will see further improvements in start-up and warm-up performance. However, an AOT cache created with this option cannot be used when certain command-line parameters are specified in the Production phase. Please see <b>JEP 483</b> [https://openjdk.org/jeps/483] for a detailed discussion of -XX:+AOTClassLinking and its restrictions.</dd>
</dl>
<p>When -XX:AOTMode <i>is used</i> in the command-line, AOTClassLinking is automatically enabled. To disable it, you must explicitly pass the -XX:-AOTClassLinking option. When -XX:AOTMode <i>is not used</i> in the command-line, AOTClassLinking is disabled by default to provide full compatibility with traditional CDS options such as `-Xshare:dump.</p>
<p>The first occurrence of the special sequence %p in *configfile* and<i>cachefile</i> is replaced with the process ID of the JVM process launched in the command-line, and likewise the first occurrence of %t is replace by the JVM's startup timestamp. (After replacement there must be no further occurrences of %p or %t, to prevent problems with sub-processes.) For example:</p> <p>java -XX:AOTConfiguration=foo%p.aotconfig -XX:AOTCacheOutput=foo%p.aot -cp foo.jar Foo</p> <p>will create two files: foopid123.aotconfig and foopid123.aot, where 123 is the process ID of the JVM that has executed the application Foo.</p> <h2>PERFORMANCE TUNING EXAMPLES</h2>
<p>You can use the Java advanced runtime options to optimize the performance of your applications.</p> <h3>Tuning for Higher Throughput</h3>
<p>Use the following commands and advanced options to achieve higher throughput performance for your application:</p> <p>java -server -XX:+UseParallelGC -XX:+UseLargePages -Xmn10g -Xms26g -Xmx26g</p> <h3>Tuning for Lower Response Time</h3>
<p>Use the following commands and advanced options to achieve lower response times for your application:</p> <p>java -XX:+UseG1GC -XX:MaxGCPauseMillis=100</p> <h3>Keeping the Java Heap Small and Reducing the Dynamic Footprint of Embedded Applications</h3>
<p>Use the following advanced runtime options to keep the Java heap small and reduce the dynamic footprint of embedded applications:</p> <p>-XX:MaxHeapFreeRatio=10 -XX:MinHeapFreeRatio=5</p> <p><b>Note:</b> The defaults for these two options are 70% and 40% respectively. Because performance sacrifices can occur when using these small settings, you should optimize for a small footprint by reducing these settings as much as possible without introducing unacceptable performance degradation.</p> <h2>EXIT STATUS</h2>
<p>The following exit values are typically returned by the launcher when the launcher is called with the wrong arguments, serious errors, or exceptions thrown by the JVM. However, a Java application may choose to return any value by using the API call System.exit(exitValue). The values are:</p>
<ul> <li>0: Successful completion</li> <li>&gt;0: An error occurred</li>
</ul>
