---

title: "rhino(1)"
name: "rhino"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rhino/"
description: "rhino – invokes the JavaScript shell for running scripts in batch mode or interactive"
---

<p>rhino – invokes the JavaScript shell for running scripts in batch mode or interactive</p>
 <h2>SYNOPSIS</h2>
<pre><code>rhino [options] script_filename_or_url [script_arguments]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>rhino</b> command.</p>
<p><b>rhino</b> is a start script for the rhino JavaScript shell which provides a simple way to run scripts in batch mode or an interactive environment for exploratory programming.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-debug<b></b></dt> 
<dd>Generate debug information. This will set the optimization level to zero.</dd> 
<dt>-e <i>script_source</i></dt> 
<dd>Executes script_source as a JavaScript script.</dd> 
<dt>-encoding <i>characterEncoding</i></dt> 
<dd>Set the character encoding to apply in case it could not be detected.</dd> 
<dt>-f <i>script_filename_or_url</i></dt> 
<dd>Reads script_filename_or_url content and execute it as a JavaScript script.</dd> 
<dt>-fatal-warnings<i></i></dt> 
<dd>Set warnings as errors.</dd> 
<dt>-help, -?<i></i></dt> 
<dd>Display help.</dd> 
<dt>-modules <i>module</i></dt> 
<dd>Add a module to the path.</dd> 
<dt>-opt, -O <i>optLevel</i></dt> 
<dd>Optimizes at level optLevel, which must be an integer between 0 and 9.</dd> 
<dt>-require<i></i></dt> 
<dd>Use require().</dd> 
<dt>-sandbox<i></i></dt> 
<dd>The created require() instances will be sandboxed.</dd> 
<dt>-sealedlib<i></i></dt> 
<dd>Use a sealed standard library.</dd> 
<dt>-strict<i></i></dt> 
<dd>Set strict mode.</dd> 
<dt>-version <i>versionNumber</i></dt> 
<dd>Specifies the language version to compile with. It must be one of 100, 110, 120, 130, 140, 150, 160, 170, 180 or 200.</dd> 
<dt>-w<i></i></dt> 
<dd>Report warnings.  </dd>
</dl> <h2>PREDEFINED PROPERTIES</h2>
<p>Scripts executing in the shell have access to some additional properties of the top-level object.</p>

<dl> 
<dt>arguments</dt> 
<dd>The arguments object is an array containing the strings of all the arguments given at the command line when the shell was invoked.</dd> 
<dt>help()</dt> 
<dd>Executing the help function will print usage and help messages.</dd> 
<dt>defineClass(<i>className</i>)</dt> 
<dd>Define an extension using the Java class named with the string argument className. Uses ScriptableObject.defineClass() to define the extension.</dd> 
<dt>deserialize(<i>filename</i>)</dt> 
<dd>Restore from the specified file an object previously written by a call to serialize.</dd> 
<dt>load(<i>[filename,...]</i>)</dt> 
<dd>Load JavaScript source files named by string arguments. If multiple arguments are given, each file is read in and executed in turn.</dd> 
<dt>loadClass(<i>className</i>)</dt> 
<dd>Load and execute the class named by the string argument className. The class must be a class that implements the Script interface, as will any script compiled by jsc.</dd> 
<dt>print(<i>[expr...]</i>)</dt> 
<dd>Evaluate and print expressions. Evaluates each expression, converts the result to a string, and prints it.</dd> 
<dt>readFile(<i>path[,characterCoding]</i>)</dt> 
<dd>Read given file and convert its bytes to a string using the specified character coding or default character coding if explicit coding argument is not given.</dd> 
<dt>readUrl(<i>url[,characterCoding]</i>)</dt> 
<dd>Open an input connection to the given string url, read all its bytes and convert them to a string using the specified character coding or default character coding if explicit coding argument is not given.</dd> 
<dt>runCommand(<i>commandName,[arg,...][options]</i>)</dt> 
<dd>Execute the specified command with the given argument and options as a separate process and return the exit status of the process. For details, see JavaDoc for org.mozilla.javascript.tools.shell.Global#runCommand.</dd> 
<dt>setTimeout(<i>function[,delay,arg,...]</i>)</dt> 
<dd>Execute &quot;function&quot; after &quot;delay&quot; milliseconds. (If &quot;delay&quot; is not set, then it is set to 0.) Pass any trailing parameters as arguments. Timeouts run after the current function is done executing, and in the interactive shell, only after the shell is exited. Return an ID that may be passed to &quot;clearTimeout&quot;.</dd> 
<dt>clearTimeout(<i>id</i>)</dt> 
<dd>Cancel a timeout set using &quot;setTimeout&quot;.</dd> 
<dt>serialize(<i>object,filename</i>)</dt> 
<dd>Serialize the given object to the specified file.</dd> 
<dt>spawn(<i>functionOrScript</i>)</dt> 
<dd>Run the given function or script in a different thread.</dd> 
<dt>sync(<i>function</i>)</dt> 
<dd>creates a synchronized function (in the sense of a Java synchronized method) from an existing function. The new function synchronizes on the this object of its invocation.</dd> 
<dt>quit()</dt> 
<dd>Quit shell. The shell will also quit in interactive mode if an end-of-file character is typed at the prompt.</dd> 
<dt>version(<i>[number]</i>)</dt> 
<dd>Get or set JavaScript version number. If no argument is supplied, the current version number is returned. If an argument is supplied, it is expected to be one of 100, 110, 120, 130, 150, 160, 170, 180 or 200 to indicate JavaScript version 1.0, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.8 or ECMAScript 6 respectively.</dd> 
<dt>write(<i>[expr...]</i>)</dt> 
<dd>Evaluate and print expressions like in &quot;print&quot;, but without the trailing newline.</dd> 
<dt>console</dt> 
<dd>The console object provides a simple debugging console similar to the console object provided by web browsers.</dd>
</dl> <dl> 
<dt>console.log(<i>format[arg,...]</i>)</dt> 
<dd>For general output of logging information. String substitution and additional arguments are supported. Prints formatted text according to the format and args supplied with &quot;INFO&quot; prefix. This function is identical to console.info(<i>format</i>[arg,...]).</dd> 
<dt>console.trace(<i>format[arg,...]</i>)</dt> 
<dd>This function is identical to console.log(<i>format</i>[arg,...]) except it prints &quot;TRACE&quot; prefix instead of &quot;INFO&quot;.</dd> 
<dt>console.debug(<i>format[arg,...]</i>)</dt> 
<dd>This function is identical to console.log(<i>format</i>[arg,...]) except it prints &quot;DEBUG&quot; prefix instead of &quot;INFO&quot;.</dd> 
<dt>console.info(<i>format[arg,...]</i>)</dt> 
<dd>This function is identical to console.log(<i>format</i>[arg,...]).</dd> 
<dt>console.warn(<i>format[arg,...]</i>)</dt> 
<dd>This function is identical to console.log(<i>format</i>[arg,...]) except it prints &quot;WARN&quot; prefix instead of &quot;INFO&quot;.</dd> 
<dt>console.error(<i>format[arg,...]</i>)</dt> 
<dd>This function is identical to console.log(<i>format</i>[arg,...]) except it prints &quot;ERROR&quot; prefix instead of &quot;INFO&quot;.</dd> 
<dt>console.assert(<i>expression[arg,...]</i>)</dt> 
<dd>Prints error if expression is false. If args are supplied, they will be printed also.</dd> 
<dt>console.count(<i>[label]</i>)</dt> 
<dd>Increases the counter of label by one which starts from zero and prints the label and value after increment. If label is not supplied, &quot;default&quot; is the label.</dd> 
<dt>console.countReset(<i>[label]</i>)</dt> 
<dd>Resets the counter of label to zero. If label is not supplied, &quot;default&quot; is the label.</dd> 
<dt>console.time(<i>[label]</i>)</dt> 
<dd>Starts a timer of label. Use console.timeEnd(<i>[label]</i>) to stop the timer and print the elapsed time. Use console.timeLog(<i>[label]</i>) to print the elapsed time without stopping the timer.</dd> 
<dt>console.timeLog(<i>[label]</i>)</dt> 
<dd>See console.time(<i>[label]</i>).</dd> 
<dt>console.timeEnd(<i>[label]</i>)</dt> 
<dd>See console.time(<i>[label]</i>).</dd>
</dl>  <h2>SEE ALSO</h2>
<p>The archived online documentation under <a href="https://web.archive.org/web/20210507045220/https://developer.mozilla.org/en-US/docs/Mozilla/Projects/Rhino/Shell"><i>https://developer.mozilla.org/en-US/docs/Mozilla/Projects/Rhino/Shell</i></a></p>
 <h2>AUTHOR</h2>
<p>This manual page was created by Wolfgang Baer &lt;WBaer@gmx.de&gt;, see Git history for later modifications.</p>
