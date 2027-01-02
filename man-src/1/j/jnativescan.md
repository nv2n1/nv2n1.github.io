---
title: "jnativescan(1)"
name: "jnativescan"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jnativescan/"
description: "jnativescan – static analysis tool that scans one or more jar files for uses of native functionalities, such as restricted method calls or native method declarations."
---

<p>jnativescan – static analysis tool that scans one or more jar files for uses of native functionalities, such as restricted method calls or native method declarations.</p> <h2>SYNOPSIS</h2>
<p>jnativescan [options]</p><dl> 
<dt><i>options</i></dt> 
<dd>See <b>Options for the jnativescan Command</b></dd>
</dl><h2>DESCRIPTION</h2>
<p>The jnative tool is a static analysis tool provided by the JDK that scans a JAR file for uses of native functionalities, such as restricted method calls or native method declarations.</p>
<p>jnativescan accepts a runtime class path and module path configuration, as well as a set of root modules, and a target release. It scans the jars on the class and module paths, and reports uses of native functionalities either in a tree like structure, which also identifies that calling classes and methods, or as a list of module names when the --print-native-access flag is specified.</p> <h2>OPTIONS FOR THE JNATIVESCAN COMMAND</h2>
<p>The following options are available:</p>
<dl> 
<dt>--class-path <i>path</i></dt> 
<dd>Used to specify a list of paths pointing to jar files to be scanned.</dd>
</dl>
<p>All jar files specified through this list will be scanned. If a jar file contains a Class-Path attribute in its manifest, jar files listed there will be scanned as well. Jar files listed in the Class-Path manifest attribute that can not be found are ignored. All the jar files found are treated as if they belonged to the unnamed module.</p>
<dl> 
<dt>--module-path <i>path</i></dt> 
<dd>Used to specify a list of paths pointing to jar files or directories containing jar files, that the tool can use to find modules that need to be scanned. The list of jar files that will be scanned depends on the --add-modules option.</dd>
</dl>
<p>For both the --class-path and --module-path options, <i>path</i> should be a search path that consists of one or more jar files, separated by the system-specific path separator. For example:</p><dl> 
<dt>•</dt> 
<dd><b>Linux and macOS:</b></dd>
</dl> <p>--class-path /some/foo.jar:/another/different/bar.jar</p> <p><b>Note:</b> On Windows, use a semicolon (;) as the separator instead of a colon (:).</p><dl> 
<dt>•</dt> 
<dd><b>Windows:</b></dd>
</dl> <p>--class-path C:\some\foo.jar;C:\another\different\bar.jar</p> <dl> 
<dt>--add-modules <i>module[,module...]</i></dt> 
<dd>Used to specify a comma-separated list of module names that indicate the root modules to scan. All the root modules will be scanned, as well as any modules that they depend on. This includes dependencies on service implementations specified through the uses directive in a module's module-info file. All modules found on the module path that provide an implementation of such a service will be scanned as well.</dd> 
<dt>--release <i>version</i></dt> 
<dd>Used to specify the Java SE release that specifies the set of restricted methods to scan for. For multi-release jar files, this option also indicates the version of class file that should be loaded from the jar. This option should be set to the version of the runtime under which the application is eventually intended to be run. If this flag is omitted, the version of jnativescan is used as release version, which is the same as the version of the JDK that the tool belongs to.</dd> 
<dt>--print-native-access</dt> 
<dd>Print a comma-separated list of module names that use native functionalities, instead of the default tree structure.</dd> 
<dt>--help or -h</dt> 
<dd>Prints out a full help message.</dd> 
<dt>--version</dt> 
<dd>Prints out the abbreviated version string of the tool.</dd>
</dl> <h2>EXAMPLE OF jnativescan USE</h2>
<p>jnativescan accepts a runtime configuration in the form of a class path, module path, set of root modules, and a target release version. For the class path, the tool will scan all jar files, including those found recursively through the Class-Path manifest attribute. For the module path, the tool scans all root modules specified through --add-modules, and any (transitive) dependence of the root modules, including any modules that contain service implementations that are used by a scanned module.</p>
<p>By default, the tool prints out which jars, classes, and methods use native functionalities, in a tree-like structure. The following is an example output:</p>
<dl> 
 
<dd> <pre>$ jnativescan --class-path app.jar
app.jar (ALL-UNNAMED):
  foo.Main:
    foo.Main::main(String[])void references restricted methods:
      java.lang.foreign.MemorySegment::reinterpret(long)MemorySegment
    foo.Main::nativeMethod()void is a native method declaration
    </pre> </dd>
</dl>
<p>app.jar (ALL-UNNAMED) is the path to the jar file, with the module name in parentheses behind it. Since in this case the jar file appears on the class path, ALL-UNNAMED is printed to indicate the unnamed module. The second line of the output, foo.Main, indicates that methods using native functionalities were found in the foo.Main class. The next line:</p>
<dl> 
 
<dd> <pre>    foo.Main::main(String[])void references restricted methods:
    </pre> </dd>
</dl>
<p>Indicates that the main(String[]) method in the foo.Main class references a restricted method, which is listed on the following line as:</p>
<dl> 
 
<dd> <pre>      java.lang.foreign.MemorySegment::reinterpret(long)MemorySegment
    </pre> </dd>
</dl>
<p>Lastly, the text:</p>
<dl> 
 
<dd> <pre>    foo.Main::nativeMethod()void is a native method declaration
    </pre> </dd>
</dl>
<p>Indicates that the foo.Main class contains a declaration of a native method named nativeMethod.</p>
<p>If we add --print-native-access to the example command line, we instead get a list of the names of modules that contain accesses to native functionalities:</p>
<dl> 
 
<dd> <pre>$ jnativescan --class-path app.jar --print-native-access
ALL-UNNAMED
    </pre> </dd>
</dl>
<p>In this case the output consists of just ALL-UNNAMED, which indicates a jar file on the class path, that is, in the unnamed module, contains an access to native functionalities.</p>
