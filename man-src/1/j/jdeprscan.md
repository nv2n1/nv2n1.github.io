---
title: "jdeprscan(1)"
name: "jdeprscan"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jdeprscan/"
description: "jdeprscan – static analysis tool that scans a jar file (or some other aggregation of class files) for uses of deprecated API elements"
---

<p>jdeprscan – static analysis tool that scans a jar file (or some other aggregation of class files) for uses of deprecated API elements</p> <h2>SYNOPSIS</h2>
<p>jdeprscan [options] {dir|jar|class}</p><dl> 
<dt><i>options</i></dt> 
<dd>See <b>Options for the jdeprscan Command</b></dd> 
<dt><i>dir</i>|<i>jar</i>|<i>class</i></dt> 
<dd>jdeprscan command scans each argument for usages of deprecated APIs. The arguments can be a:</dd>
</dl><ul> <li><i>dir</i>: Directory</li> <li><i>jar</i>: JAR file</li> <li><i>class</i>: Class name or class file The class name should use a dot (.) as a separator. For example: java.lang.Thread For nested classes, the dollar sign $ separator character should be used. For example: java.lang.Thread$State A class file can also be named. For example: build/classes/java/lang/Thread$State.class</li>
</ul><h2>DESCRIPTION</h2>
<p>The jdeprscan tool is a static analysis tool provided by the JDK that scans a JAR file or some other aggregation of class files for uses of deprecated API elements. The deprecated APIs identified by the jdeprscan tool are only those that are defined by Java SE. Deprecated APIs defined by third-party libraries aren't reported.</p>
<p>To scan a JAR file or a set of class files, you must first ensure that all of the classes that the scanned classes depend upon are present in the class path. Set the class path using the --class-path option described in <b>Options for the jdeprscan Command</b>. Typically, you would use the same class path as the one that you use when invoking your application.</p>
<p>If the jdeprscan can't find all the dependent classes, it will generate an error message for each class that's missing. These error messages are typically of the form:</p> <p>error: cannot find class ...</p> <p>If these errors occur, then you must adjust the class path so that it includes all dependent classes.</p> <h2>OPTIONS FOR THE JDEPRSCAN COMMAND</h2>
<p>The following options are available:</p>
<dl> 
<dt>--class-path <i>path</i></dt> 
<dd>Provides a search path for resolution of dependent classes.</dd>
</dl>
<p><i>path</i> can be a search path that consists of one or more directories separated by the system-specific path separator. For example:</p><dl> 
<dt>•</dt> 
<dd><b>Linux and macOS:</b></dd>
</dl> <p>--class-path /some/directory:/another/different/dir</p> <p><b>Note:</b> On Windows, use a semicolon (;) as the separator instead of a colon (:).</p><dl> 
<dt>•</dt> 
<dd><b>Windows:</b></dd>
</dl> <p>--class-path \some\directory;\another\different\dir</p> <dl> 
<dt>--for-removal</dt> 
<dd>Limits scanning or listing to APIs that are deprecated for removal. Can't be used with a release value of 6, 7, or 8.</dd> 
<dt>--full-version</dt> 
<dd>Prints out the full version string of the tool.</dd> 
<dt>--help or -h</dt> 
<dd>Prints out a full help message.</dd> 
<dt>--list or -l</dt> 
<dd>Prints the set of deprecated APIs. No scanning is done, so no directory, jar, or class arguments should be provided.</dd> 
<dt>--release 6|7|8|9</dt> 
<dd>Specifies the Java SE release that provides the set of deprecated APIs for scanning.</dd> 
<dt>--verbose or -v</dt> 
<dd>Enables additional message output during processing.</dd> 
<dt>--version</dt> 
<dd>Prints out the abbreviated version string of the tool.</dd>
</dl> <h2>EXAMPLE OF JDEPRSCAN OUTPUT</h2>
<p>The JAR file for this library will be named something similar to commons-math3-3.6.1.jar. To scan this JAR file for the use of deprecated APIs, run the following command:</p> <p>jdeprscan commons-math3-3.6.1.jar</p> <p>This command produces several lines of output. For example, one line of output might be:</p>
<dl> 
 
<dd> <pre>class org/apache/commons/math3/util/MathUtils uses deprecated method java/lang/Double::&lt;init&gt;(D)V
    </pre> </dd>
</dl>
<p><b>Note:</b></p>
<p>The class name is specified using the slash-separated binary name as described in JVMS 4.2.1. This is the form used internally in class files.</p>
<p>The deprecated API it uses is a method on the java.lang.Double class.</p>
<p>The name of the deprecated method is &lt;init&gt;, which is a special name that means that the method is actually a constructor. Another special name is &lt;clinit&gt;, which indicates a class static initializer.</p>
<p>Other methods are listed just by their method name. Following the method name is the argument list and return type:</p> <p>(D)V</p> <p>This indicates that it takes just one double value (a primitive) and returns void. The argument and return types can become cryptic. For example, another line of output might be:</p>
<dl> 
 
<dd> <pre>class org/apache/commons/math3/util/Precision uses deprecated method java/math/BigDecimal::setScale(II)Ljava/math/BigDecimal;
    </pre> </dd>
</dl>
<p>In this line of output, the deprecated method is on class java.math.BigDecimal, and the method is setScale(). In this case, the (II) means that it takes two int arguments. The Ljava/math/BigDecimal; after the parentheses means that it returns a reference to java.math.BigDecimal.</p> <h2>JDEPRSCAN ANALYSIS CAN BE VERSION-SPECIFIC</h2>
<p>You can use jdeprscan relative to the previous three JDK releases. For example, if you are running JDK 9, then you can check against JDK 8, 7, and 6.</p>
<p>As an example, look at this code snippet:</p>
<dl> 
 
<dd> <pre>public class Deprecations {
   SecurityManager sm = new RMISecurityManager();    // deprecated in 8
   Boolean b2 = new Boolean(true);          // deprecated in 9
}
    </pre> </dd>
</dl>
<p>The complete class compiles without warnings in JDK 7.</p>
<p>If you run jdeprscan on a system with JDK 9, then you see:</p>
<dl> 
 
<dd> <pre>$ jdeprscan --class-path classes --release 7 example.Deprecations
(no output)
    </pre> </dd>
</dl>
<p>Run jdeprscan with a release value of 8:</p>
<dl> 
 
<dd> <pre>$ jdeprscan --class-path classes --release 8 example.Deprecations
class example/Deprecations uses type java/rmi/RMISecurityManager deprecated
class example/Deprecations uses method in type java/rmi/RMISecurityManager deprecated
    </pre> </dd>
</dl>
<p>Run jdeprscan on JDK 9:</p>
<dl> 
 
<dd> <pre>$ jdeprscan --class-path classes example.Deprecations
class example/Deprecations uses type java/rmi/RMISecurityManager deprecated
class example/Deprecations uses method in type java/rmi/RMISecurityManager deprecated
class example/Deprecations uses method java/lang/Boolean &lt;init&gt; (Z)V deprecated
    </pre> </dd>
</dl>
