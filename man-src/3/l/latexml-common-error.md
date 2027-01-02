---
title: "LaTeXML::Common::Error(3)"
name: "latexml-common-error"
section: "3"
letter: "l"
url: "/docs/linux/man/3-latexml-common-error/"
description: "\"LaTeXML::Common::Error\" – Error and Progress Reporting and Logging support."
---

<p>&quot;LaTeXML::Common::Error&quot; – Error and Progress Reporting and Logging support.</p> <h2>DESCRIPTION</h2>
<p>&quot;LaTeXML::Common::Error&quot; does some simple stack analysis to generate more informative, readable, error messages for LaTeXML. Its routines are used by the error reporting methods from LaTeXML::Global, namely &quot;Warn&quot;, &quot;Error&quot; and &quot;Fatal&quot;.</p>
<p>The general idea is that a minimal amount should be printed to STDERR (possibly with colors, spinners, etc if it is a terminal), and more complete information is printed to a log file. Neither of these are enabled, by default; see below.</p>
<dl> 
<dt>&quot;SetVerbosity($verbosity);&quot;</dt> 
<dd>Controls the verbosity of output to the terminal; default is 0, higher gives more information, lower gives less. A verbosity less than 0 inhibits all output to STDERR.</dd> 
<dt>&quot;UseSTDERR(); ... UseSTDERR(undef);&quot;</dt> 
<dd>&quot;UseSTDERR();&quot; Enables and initializes STDERR to accept messages. If this is not called, there will be no output to STDERR. &quot;UseSTDERR(undef);&quot; disables STDERR from further messages.</dd> 
<dt>&quot;UseLog($path, $append); ... UseLog(undef);&quot;</dt> 
<dd>&quot;UseLog($path, $append);&quot; opens a log file on the given path. If $append is true, this file will be appended to, otherwise, it will be created initially empty. If this is not called, there will be no log file. &quot;UseLog(undef);&quot; disables and closes the log file.</dd>
</dl> <h3>Error Reporting</h3>
<p>The Error reporting functions all take a similar set of arguments, the differences are in the implied severity of the situation, and in the amount of detail that will be reported.</p>
<p>The $category is a string naming a broad category of errors, such as &quot;undefined&quot;. The set is open-ended, but see the manual for a list of recognized categories. $object is the object whose presence or lack caused the problem.</p>
<p>$where indicates where the problem occurred; passs in the $gullet or $stomach if the problem occurred during expansion or digestion; pass in a document node if it occurred there. A string will be used as is; if an undefined value is used, the error handler will try to guess.</p>
<p>The $message should be a somewhat concise, but readable, explanation of the problem, but ought to not refer to the document or any &quot;incident specific&quot; information, so as to support indexing in build systems. @details provides additional lines of information that may be indident specific.</p>
<dl> 
<dt>&quot;Fatal($category,$object,$where,$message,@details);&quot;</dt> 
<dd>Signals an fatal error, printing $message along with some context. In verbose mode a stack trace is printed.</dd> 
<dt>&quot;Error($category,$object,$where,$message,@details);&quot;</dt> 
<dd>Signals an error, printing $message along with some context. If in strict mode, this is the same as <b>Fatal()</b>. Otherwise, it attempts to continue processing..</dd> 
<dt>&quot;Warn($category,$object,$where,$message,@details);&quot;</dt> 
<dd>Prints a warning message along with a short indicator of the input context, unless verbosity is quiet.</dd> 
<dt>&quot;Info($category,$object,$where,$message,@details);&quot;</dt> 
<dd>Prints an informational message along with a short indicator of the input context, unless verbosity is quiet.</dd>
</dl> <h3>Progress Reporting</h3>
<dl> 
<dt>&quot;Note($message);&quot;</dt> 
<dd>General status message, printed whenever verbosity at or above 0, to both STDERR and the Log file (when enabled).</dd> 
<dt>&quot;NoteLog($message);&quot;</dt> 
<dd>Prints a status message to the Log file (when enabled).</dd> 
<dt>&quot;NoteSTDERR($message);&quot;</dt> 
<dd>Prints a status message to the terminal (STDERR) (when enabled).</dd> 
<dt>&quot;ProgressSpinup($stage);&quot;</dt> 
<dd>Begin a processing stage, which will be ended with ProgressSpindown($stage); This prints a message to the log such as &quot;(stage... runtime)&quot;, where runtime is the time required. In conjunction with ProgressStep(), creates a progress spinner on STDERR.</dd> 
<dt>&quot;ProgressSpinup($stage);&quot;</dt> 
<dd>End a processing stage bugin with &quot;ProgressSpindown($stage);&quot;.</dd> 
<dt>&quot;ProgressStep();&quot;</dt> 
<dd>Steps a progress spinner on STDERR.</dd>
</dl> <h3>Debugging</h3>
<p>Debugging statements may be embedded throughout the program. These are associated with a feature keyword. A given feature is enabled using the command-line option &quot;--debug=feature&quot;.</p>
<dl> 
<dt>&quot;Debug($message) if $LaTeXML::DEBUG{$feature}&quot;</dt> 
<dd>Prints $message if debugging has been enabled for the given feature.</dd> 
<dt>&quot;DebuggableFeature($feature,$description)&quot;</dt> 
<dd>Declare that $feature is a known debuggable feature, and give a description of it.</dd> 
<dt>CheckDebuggable()</dt> 
<dd>A untility to check and report if all requested debugging features actually have debugging messages declared.</dd>
</dl> <h3>Internal Functions</h3>
<p>No user serviceable parts inside. These symbols are not exported.</p>
<dl> 
<dt>&quot;$string = LaTeXML::Common::Error::generateMessage($typ,$msg,$lng,@more);&quot;</dt> 
<dd>Constructs an error or warning message based on the current stack and the current location in the document. $typ is a short string characterizing the type of message, such as &quot;Error&quot;. $msg is the error message itself. If $lng is true, will generate a more verbose message; this also uses the VERBOSITY set in the $STATE. Longer messages will show a trace of the objects invoked on the stack, @more are additional strings to include in the message.</dd> 
<dt>&quot;$string = LaTeXML::Common::Error::stacktrace;&quot;</dt> 
<dd>Return a formatted string showing a trace of the stackframes up until this function was invoked.</dd> 
<dt>&quot;@objects = LaTeXML::Common::Error::objectStack;&quot;</dt> 
<dd>Return a list of objects invoked on the stack. This procedure only considers those stackframes which involve methods, and the objects are those (unique) objects that the method was called on.</dd>
</dl> <h2>AUTHOR</h2>
<p>Bruce Miller &lt;bruce.miller@nist.gov&gt;</p> <h2>COPYRIGHT</h2>
<p>Public domain software, produced as part of work done by the United States Government &amp; not subject to copyright in the US.</p>
