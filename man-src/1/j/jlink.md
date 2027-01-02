---
title: "jlink(1)"
name: "jlink"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jlink/"
description: "jlink – assemble and optimize a set of modules and their dependencies into a custom runtime image"
---

<p>jlink – assemble and optimize a set of modules and their dependencies into a custom runtime image</p> <h2>SYNOPSIS</h2>
<p>jlink [options] --module-path modulepath --add-modules module[,module...]</p><dl> 
<dt><i>options</i></dt> 
<dd>Command-line options separated by spaces. See <b>jlink Options</b>.</dd> 
<dt><i>modulepath</i></dt> 
<dd>The path where the jlink tool discovers observable modules. These modules can be modular JAR files, JMOD files, or exploded modules.</dd> 
<dt><i>module</i></dt> 
<dd>The names of the modules to add to the runtime image. The jlink tool adds these modules and their transitive dependencies.</dd>
</dl><h2>DESCRIPTION</h2>
<p>The jlink tool links a set of modules, along with their transitive dependences, to create a custom runtime image.</p>
<p><b>Note:</b></p>
<p>Developers are responsible for updating their custom runtime images.</p> <h2>JLINK OPTIONS</h2>
<dl> 
<dt>--add-modules <i>mod</i>[,<i>mod</i>...]</dt> 
<dd>Adds the named modules, <i>mod</i>, to the default set of root modules. The default set of root modules is empty.</dd> 
<dt>--bind-services</dt> 
<dd>Link service provider modules and their dependencies.</dd> 
<dt>-c ={0|1|2} or --compress={0|1|2}</dt> 
<dd>Enable compression of resources:</dd>
</dl> <ul> <li>0: No compression</li> <li>1: Constant string sharing</li> <li>2: ZIP</li>
</ul> <dl> 
<dt>--disable-plugin <i>pluginname</i></dt> 
<dd>Disables the specified plug-in. See <b>jlink Plug-ins</b> for the list of supported plug-ins.</dd> 
<dt>--endian {little|big}</dt> 
<dd>Specifies the byte order of the generated image. The default value is the format of your system's architecture.</dd> 
<dt>-h or --help</dt> 
<dd>Prints the help message.</dd> 
<dt>--ignore-signing-information</dt> 
<dd>Suppresses a fatal error when signed modular JARs are linked in the runtime image. The signature-related files of the signed modular JARs aren't copied to the runtime image.</dd> 
<dt>--launcher <i>command</i>=<i>module</i> or --launcher <i>command</i>=<i>module</i>/<i>main</i></dt> 
<dd>Specifies the launcher command name for the module or the command name for the module and main class (the module and the main class names are separated by a slash (/)).</dd> 
<dt>--limit-modules <i>mod</i>[,<i>mod</i>...]</dt> 
<dd>Limits the universe of observable modules to those in the transitive closure of the named modules, mod, plus the main module, if any, plus any further modules specified in the --add-modules option.</dd> 
<dt>--list-plugins</dt> 
<dd>Lists available plug-ins, which you can access through command-line options; see <b>jlink Plug-ins</b>.</dd> 
<dt>-p or --module-path <i>modulepath</i></dt> 
<dd>Specifies the module path.</dd>
</dl>
<p>If this option is not specified, then the default module path is $JAVA_HOME/jmods. This directory contains the java.base module and the other standard and JDK modules. If this option is specified but the java.base module cannot be resolved from it, then the jlink command appends $JAVA_HOME/jmods to the module path.</p>
<dl> 
<dt>--no-header-files</dt> 
<dd>Excludes header files.</dd> 
<dt>--no-man-pages</dt> 
<dd>Excludes man pages.</dd> 
<dt>--output <i>path</i></dt> 
<dd>Specifies the location of the generated runtime image.</dd> 
<dt>--save-opts <i>filename</i></dt> 
<dd>Saves jlink options in the specified file.</dd> 
<dt>--suggest-providers [<i>name</i>, ...]</dt> 
<dd>Suggest providers that implement the given service types from the module path.</dd> 
<dt>--version</dt> 
<dd>Prints version information.</dd> 
<dt>@<i>filename</i></dt> 
<dd>Reads options from the specified file.</dd>
</dl>
<p>An options file is a text file that contains the options and values that you would typically enter in a command prompt. Options may appear on one line or on several lines. You may not specify environment variables for path names. You may comment out lines by prefixing a hash symbol (#) to the beginning of the line. The following is an example of an options file for the jlink command:</p><dl> 
 
<dd> <pre>#Wed Dec 07 00:40:19 EST 2016
--module-path mlib
--add-modules com.greetings
--output greetingsapp
    </pre> </dd>
</dl> <h2>JLINK PLUG-INS</h2>
<p><b>Note:</b></p>
<p>Plug-ins not listed in this section aren't supported and are subject to change.</p>
<p>For plug-in options that require a <i>pattern-list</i>, the value is a comma-separated list of elements, with each element using one the following forms:</p>
<ul> <li><i>glob-pattern</i></li> <li>glob:<i>glob-pattern</i></li> <li>regex:<i>regex-pattern</i></li> <li>@<i>filename</i></li>
</ul> <dl> 
<dt>•</dt> 
<dd><i>filename</i> is the name of a file that contains patterns to be used, one pattern per line.</dd>
</dl> <p>For a complete list of all available plug-ins, run the command jlink --list-plugins.</p> <h3>Plugin compress</h3>
<dl> 
<dt>Options</dt> 
<dd>--compress={0|1|2}[:filter=<i>pattern-list</i>]</dd> 
<dt>Description</dt> 
<dd>Compresses all resources in the output image.</dd>
</dl> <ul> <li>Level 0: No compression</li> <li>Level 1: Constant string sharing</li> <li>Level 2: ZIP An optional <i>pattern-list</i> filter can be specified to list the pattern of files to include.</li>
</ul> <h3>Plugin include-locales</h3>
<dl> 
<dt>Options</dt> 
<dd>--include-locales=<i>langtag</i>[,<i>langtag</i>]*</dd> 
<dt>Description</dt> 
<dd>Includes the list of locales where <i>langtag</i> is a BCP 47 language tag. This option supports locale matching as defined in RFC 4647. Ensure that you add the module jdk.localedata when using this option.</dd>
</dl>
<p>Example:</p>
<p>--add-modules jdk.localedata --include-locales=en,ja,*-IN</p> <h3>Plugin order-resources</h3>
<dl> 
<dt>Options</dt> 
<dd>--order-resources=<i>pattern-list</i></dd> 
<dt>Description</dt> 
<dd>Orders the specified paths in priority order. If @<i>filename</i> is specified, then each line in <i>pattern-list</i> must be an exact match for the paths to be ordered.</dd>
</dl>
<p>Example:</p>
<p>--order-resources=/module-info.class,@classlist,/java.base/java/lang/</p> <h3>Plugin strip-debug</h3>
<dl> 
<dt>Options</dt> 
<dd>--strip-debug</dd> 
<dt>Description</dt> 
<dd>Strips debug information from the output image.</dd>
</dl> <h3>Plugin generate-cds-archive</h3>
<dl> 
<dt>Options</dt> 
<dd>--generate-cds-archive</dd> 
<dt>Description</dt> 
<dd>Generate CDS archive if the runtime image supports the CDS feature.</dd>
</dl> <h2>JLINK EXAMPLES</h2>
<p>The following command creates a runtime image in the directory greetingsapp. This command links the module com.greetings, whose module definition is contained in the directory mlib.</p>
<dl> 
 
<dd> <pre>jlink --module-path mlib --add-modules com.greetings --output greetingsapp
    </pre> </dd>
</dl>
<p>The following command lists the modules in the runtime image greetingsapp:</p>
<dl> 
 
<dd> <pre>greetingsapp/bin/java --list-modules
com.greetings
java.base@11
java.logging@11
org.astro@1.0
    </pre> </dd>
</dl>
<p>The following command creates a runtime image in the directory compressedrt that's stripped of debug symbols, uses compression to reduce space, and includes French language locale information:</p>
<dl> 
 
<dd> <pre>jlink --add-modules jdk.localedata --strip-debug --compress=2 --include-locales=fr --output compressedrt
    </pre> </dd>
</dl>
<p>The following example compares the size of the runtime image compressedrt with fr_rt, which isn't stripped of debug symbols and doesn't use compression:</p>
<dl> 
 
<dd> <pre>jlink --add-modules jdk.localedata --include-locales=fr --output fr_rt
du -sh ./compressedrt ./fr_rt
23M     ./compressedrt
36M     ./fr_rt
    </pre> </dd>
</dl>
<p>The following example lists the providers that implement java.security.Provider:</p>
<dl> 
 
<dd> <pre>jlink --suggest-providers java.security.Provider
Suggested providers:
  java.naming provides java.security.Provider used by java.base
  java.security.jgss provides java.security.Provider used by java.base
  java.security.sasl provides java.security.Provider used by java.base
  java.smartcardio provides java.security.Provider used by java.base
  java.xml.crypto provides java.security.Provider used by java.base
  jdk.crypto.cryptoki provides java.security.Provider used by java.base
  jdk.crypto.ec provides java.security.Provider used by java.base
  jdk.crypto.mscapi provides java.security.Provider used by java.base
  jdk.security.jgss provides java.security.Provider used by java.base
    </pre> </dd>
</dl>
<p>The following example creates a custom runtime image named mybuild that includes only java.naming and jdk.crypto.cryptoki and their dependencies but no other providers. Note that these dependencies must exist in the module path:</p>
<dl> 
 
<dd> <pre>jlink --add-modules java.naming,jdk.crypto.cryptoki --output mybuild
    </pre> </dd>
</dl>
<p>The following command is similar to the one that creates a runtime image named greetingsapp, except that it will link the modules resolved from root modules with service binding; see the <b></b><b>Configuration.resolveAndBind</b><b></b> method.</p>
<dl> 
 
<dd> <pre>jlink --module-path mlib --add-modules com.greetings --output greetingsapp --bind-services
    </pre> </dd>
</dl>
<p>The following command lists the modules in the runtime image greetingsapp created by this command:</p>
<dl> 
 
<dd> <pre>greetingsapp/bin/java --list-modules
com.greetings
java.base@11
java.compiler@11
java.datatransfer@11
java.desktop@11
java.logging@11
java.management@11
java.management.rmi@11
java.naming@11
java.prefs@11
java.rmi@11
java.security.jgss@11
java.security.sasl@11
java.smartcardio@11
java.xml@11
java.xml.crypto@11
jdk.accessibility@11
jdk.charsets@11
jdk.compiler@11
jdk.crypto.cryptoki@11
jdk.crypto.ec@11
jdk.crypto.mscapi@11
jdk.internal.opt@11
jdk.jartool@11
jdk.javadoc@11
jdk.jdeps@11
jdk.jfr@11
jdk.jlink@11
jdk.localedata@11
jdk.management@11
jdk.management.jfr@11
jdk.naming.dns@11
jdk.naming.rmi@11
jdk.security.auth@11
jdk.security.jgss@11
jdk.zipfs@11
org.astro@1.0
    </pre> </dd>
</dl>
