---
title: "jmod(1)"
name: "jmod"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jmod/"
description: "jmod – create JMOD files and list the content of existing JMOD files"
---

<p>jmod – create JMOD files and list the content of existing JMOD files</p> <h2>SYNOPSIS</h2>
<p>jmod (create|extract|list|describe|hash) [options] jmod-file</p><p>Includes the following:</p><p>Main operation modes</p><dl> 
<dt>create</dt> 
<dd>Creates a new JMOD archive file.</dd> 
<dt>extract</dt> 
<dd>Extracts all the files from the JMOD archive file.</dd> 
<dt>list</dt> 
<dd>Prints the names of all the entries.</dd> 
<dt>describe</dt> 
<dd>Prints the module details.</dd> 
<dt>hash</dt> 
<dd>Determines leaf modules and records the hashes of the dependencies that directly and indirectly require them.</dd>
</dl><p>Options</p><dl> 
<dt><i>options</i></dt> 
<dd>See <b>Options for jmod</b>.</dd>
</dl><p>Required</p><dl> 
<dt><i>jmod-file</i></dt> 
<dd>Specifies the name of the JMOD file to create or from which to retrieve information.</dd>
</dl><h2>DESCRIPTION</h2>
<p><b>Note:</b> For most development tasks, including deploying modules on the module path or publishing them to a Maven repository, continue to package modules in modular JAR files. The jmod tool is intended for modules that have native libraries or other configuration files or for modules that you intend to link, with the <b>jlink</b> tool, to a runtime image.</p>
<p>The JMOD file format lets you aggregate files other than .class files, metadata, and resources. This format is transportable but not executable, which means that you can use it during compile time or link time but not at run time.</p>
<p>Many jmod options involve specifying a path whose contents are copied into the resulting JMOD files. These options copy all the contents of the specified path, including subdirectories and their contents, but exclude files whose names match the pattern specified by the --exclude option.</p>
<p>With the --hash-modules option or the jmod hash command, you can, in each module's descriptor, record hashes of the content of the modules that are allowed to depend upon it, thus &quot;tying&quot; together these modules. This enables a package to be exported to one or more specifically-named modules and to no others through qualified exports. The runtime verifies if the recorded hash of a module matches the one resolved at run time; if not, the runtime returns an error.</p> <h2>OPTIONS FOR JMOD</h2>
<dl> 
<dt>--class-path <i>path</i></dt> 
<dd>Specifies the location of application JAR files or a directory containing classes to copy into the resulting JMOD file.</dd> 
<dt>--cmds <i>path</i></dt> 
<dd>Specifies the location of native commands to copy into the resulting JMOD file.</dd> 
<dt>--compress <i>compress</i></dt> 
<dd>Specifies the compression to use in creating the JMOD file. The accepted values are zip-[0-9], where zip-0 provides no compression, and zip-9 provides the best compression. Default is zip-6.</dd> 
<dt>--config <i>path</i></dt> 
<dd>Specifies the location of user-editable configuration files to copy into the resulting JMOD file.</dd> 
<dt>--date<i>TIMESTAMP</i></dt> 
<dd>The timestamp in ISO-8601 extended offset date-time with optional time-zone format, to use for the timestamp of the entries, e.g. &quot;2022-02-12T12:30:00-05:00&quot;.</dd> 
<dt>--dir <i>path</i></dt> 
<dd>Specifies the location where jmod puts extracted files from the specified JMOD archive.</dd> 
<dt>--dry-run</dt> 
<dd>Performs a dry run of hash mode. It identifies leaf modules and their required modules without recording any hash values.</dd> 
<dt>--exclude <i>pattern-list</i></dt> 
<dd>Excludes files matching the supplied comma-separated pattern list, each element using one the following forms:</dd>
</dl> <ul> <li><i>glob-pattern</i></li> <li>glob:<i>glob-pattern</i></li> <li>regex:<i>regex-pattern</i> See the <b></b><b>FileSystem.getPathMatcher</b><b></b> method for the syntax of <i>glob-pattern</i>. See the <b></b><b>Pattern</b><b></b> class for the syntax of <i>regex-pattern</i>, which represents a regular expression.</li>
</ul> <dl> 
<dt>--hash-modules <i>regex-pattern</i></dt> 
<dd>Determines the leaf modules and records the hashes of the dependencies directly and indirectly requiring them, based on the module graph of the modules matching the given <i>regex-pattern</i>. The hashes are recorded in the JMOD archive file being created, or a JMOD archive or modular JAR on the module path specified by the jmod hash command.</dd> 
<dt>--header-files <i>path</i></dt> 
<dd>Specifies the location of header files to copy into the resulting JMOD file.</dd> 
<dt>--help or -h</dt> 
<dd>Prints a usage message.</dd> 
<dt>--help-extra</dt> 
<dd>Prints help for extra options.</dd> 
<dt>--legal-notices <i>path</i></dt> 
<dd>Specifies the location of legal notices to copy into the resulting JMOD file.</dd> 
<dt>--libs <i>path</i></dt> 
<dd>Specifies location of native libraries to copy into the resulting JMOD file.</dd> 
<dt>--main-class <i>class-name</i></dt> 
<dd>Specifies main class to record in the module-info.class file.</dd> 
<dt>--man-pages <i>path</i></dt> 
<dd>Specifies the location of man pages to copy into the resulting JMOD file.</dd> 
<dt>--module-version <i>module-version</i></dt> 
<dd>Specifies the module version to record in the module-info.class file.</dd> 
<dt>--module-path <i>path</i> or -p <i>path</i></dt> 
<dd>Specifies the module path. This option is required if you also specify --hash-modules.</dd> 
<dt>--target-platform <i>platform</i></dt> 
<dd>Specifies the target platform.</dd> 
<dt>--version</dt> 
<dd>Prints version information of the jmod tool.</dd> 
<dt>@<i>filename</i></dt> 
<dd>Reads options from the specified file.</dd>
</dl>
<p>An options file is a text file that contains the options and values that you would ordinarily enter in a command prompt. Options may appear on one line or on several lines. You may not specify environment variables for path names. You may comment out lines by prefixinga hash symbol (#) to the beginning of the line. The following is an example of an options file for the jmod command:</p><dl> 
 
<dd> <pre>#Wed Dec 07 00:40:19 EST 2016
create --class-path mods/com.greetings --module-path mlib
  --cmds commands --config configfiles --header-files src/h
  --libs lib --main-class com.greetings.Main
  --man-pages man --module-version 1.0
  --os-arch &quot;x86_x64&quot; --os-name &quot;macOS&quot;
  --os-version &quot;10.10.5&quot; greetingsmod
    </pre> </dd>
</dl> <h2>EXTRA OPTIONS FOR JMOD</h2>
<p>In addition to the options described in <b>Options for jmod</b>, the following are extra options that can be used with the command.</p>
<dl> 
<dt>--do-not-resolve-by-default</dt> 
<dd>Exclude from the default root set of modules</dd> 
<dt>--warn-if-resolved</dt> 
<dd>Hint for a tool to issue a warning if the module is resolved. One of deprecated, deprecated-for-removal, or incubating.</dd>
</dl> <h2>JMOD CREATE EXAMPLE</h2>
<p>The following is an example of creating a JMOD file:</p>
<dl> 
 
<dd> <pre>jmod create --class-path mods/com.greetings --cmds commands
  --config configfiles --header-files src/h --libs lib
  --main-class com.greetings.Main --man-pages man --module-version 1.0
  --os-arch &quot;x86_x64&quot; --os-name &quot;macOS&quot;
  --os-version &quot;10.10.5&quot; greetingsmod
    </pre> </dd>
</dl>
<p>Create a JMOD file specifying the date for the entries as 2022 March 15 00:00:00:</p>
<dl> 
 
<dd> <pre>jmod create --class-path build/foo/classes --date 2022-03-15T00:00:00Z
   jmods/foo1.jmod
    </pre> </dd>
</dl> <h2>JMOD HASH EXAMPLE</h2>
<p>The following example demonstrates what happens when you try to link a leaf module (in this example, ma) with a required module (mb), and the hash value recorded in the required module doesn't match that of the leaf module.</p>
<dl> 
<dt>1.</dt> 
<dd>Create and compile the following .java files:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>jmodhashex/src/ma/module-info.java</dd>
<dd> <pre>module ma {
  requires mb;
}
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>jmodhashex/src/mb/module-info.java</dd>
<dd> <pre>module mb {
}
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>jmodhashex2/src/ma/module-info.java</dd>
<dd> <pre>module ma {
  requires mb;
}
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>jmodhashex2/src/mb/module-info.java</dd>
<dd> <pre>module mb {
}
    </pre> </dd></dl> <dl> 
<dt>2.</dt> 
<dd>Create a JMOD archive for each module. Create the directories jmodhashex/jmods and jmodhashex2/jmods, and then run the following commands from the jmodhashex directory, then from the jmodhashex2 directory:</dd>
</dl> <ul> <li>jmod create --class-path mods/ma jmods/ma.jmod</li> <li>jmod create --class-path mods/mb jmods/mb.jmod</li>
</ul> <dl> 
<dt>3.</dt> 
<dd>Optionally preview the jmod hash command. Run the following command from the jmodhashex directory:</dd>
</dl> <p>jmod hash --dry-run -module-path jmods --hash-modules .*</p>
<p>The command prints the following:</p>
<dl> 
 
<dd> <pre>Dry run:
mb
  hashes ma SHA-256 07667d5032004b37b42ec2bb81b46df380cf29e66962a16481ace2e71e74073a
    </pre> </dd>
</dl>
<p>This indicates that the jmod hash command (without the --dry-run option) will record the hash value of the leaf module ma in the module mb.</p> <dl> 
<dt>4.</dt> 
<dd>Record hash values in the JMOD archive files contained in the jmodhashex directory. Run the following command from the jmodhashex directory:</dd>
</dl> <p>jmod hash --module-path jmods --hash-modules .*</p> <p>The command prints the following:</p> <p>Hashes are recorded in module mb</p> <dl> 
<dt>5.</dt> 
<dd>Print information about each JMOD archive contained in the jmodhashex directory. Run the highlighted commands from the jmodhashex directory:</dd>
<dd> <pre>jmod describe jmods/ma.jmod
ma
  requires mandated java.base
  requires mb
jmod describe jmods/mb.jmod
mb
  requires mandated java.base
  hashes ma SHA-256 07667d5032004b37b42ec2bb81b46df380cf29e66962a16481ace2e71e74073a
    </pre> </dd></dl> <dl> 
<dt>6.</dt> 
<dd>Attempt to create a runtime image that contains the module ma from the directory jmodhashex2 but the module mb from the directory jmodhashex. Run the following command from the jmodhashex2 directory:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>Linux and macOS:</b></dd>
</dl> <p>jlink --module-path $JAVA_HOME/jmods:jmods/ma.jmod:../jmodhashex/jmods/mb.jmod --add-modules ma --output ma-app</p> <dl> 
<dt>•</dt> 
<dd><b>Windows:</b></dd>
</dl> <p>jlink --module-path %JAVA_HOME%/jmods;jmods/ma.jmod;../jmodhashex/jmods/mb.jmod --add-modules ma --output ma-app</p> <p>The command prints an error message similar to the following:</p>
<dl> 
 
<dd> <pre>Error: Hash of ma (a2d77889b0cb067df02a3abc39b01ac1151966157a68dc4241562c60499150d2) differs to
expected hash (07667d5032004b37b42ec2bb81b46df380cf29e66962a16481ace2e71e74073a) recorded in mb
    </pre> </dd>
</dl>
