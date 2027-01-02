---
title: "stShortUsage(3)"
name: "stshortusage"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stshortusage/"
description: "stParseArgs, stShortUsage – parse command line arguments"
---

<p>stParseArgs, stShortUsage – parse command line arguments</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;config.h&gt;
#include &lt;sttk.h&gt;
int stParseArgs (int argCount, char *argVector,
int newArgCount, char *(*newArgVector[]), OptDesc optionList[]);
void stShortUsage (char *programName, OptDesc optionList[], char *extraText);</code></pre><h2>DESCRIPTION</h2>
<p><i>stParseArgs</i> parses the command line for options previously declared in an option desription list. The programs argument count and argument vector are passed as <i>argCount</i> and <i>argVector</i>, and the option description list as <i>optionList</i> to stParseArgs. This filters out all known (from the option list) options and their arguments and returns the remaining tokens from the command line in <i>newArgVector</i> with <i>newArgCount</i>. Options on the command line must be preceded by a minus sign, otherwise they will not be recognized. The first entry in the argument vector, the program name, passes the function without any damage. stParseArgs may be invoked multiple times with different option lists.</p>
<p>The option list is an array of option definitions of the following form:</p>
<pre>typedef struct {
  char *OptName;
  int  OptKind;
  int  (*OptFunc)();
  int  *OptVar;
  char *OptStr;
} StOptDesc;<i></i></pre><p>The array is finished by an option definition containing only null entries. <i>OptName</i> is the name of the option how it appears on the command line, without the leading minus sign. The <i>OptKind</i> is a flag field defining the option type and the kind of action to be performed. Valid option types are</p><dl> 
<dt>PSWITCH</dt> 
<dd>The option is a switch and has no argument (default)</dd> 
<dt>PARG</dt> 
<dd>The option has an argument immediately following the option on the command line.</dd> 
<dt>POARG</dt> 
<dd>The option has an optional argument.</dd>
</dl>
<p>The action to be prformed on occurence of an option on the command line refers either to <i>OptFunc</i>, a function to be defined by the application or to <i>OptVar</i>, an application variable, associated with the option. The different kinds of action to be performed are</p>
<dl> 
<dt>PCALL</dt> 
<dd>Call the function OptFunc (default).</dd> 
<dt>PSET</dt> 
<dd>Set the variable OptVar to 1 (TRUE).</dd> 
<dt>PCLEAR</dt> 
<dd>Set the variable OptVar to 0 (FALSE)</dd> 
<dt>PTOGGLE</dt> 
<dd>Toggle the value of the variable OptVar between 1 (TRUE) and 0 (FALSE).</dd> 
<dt>PUSAGE</dt> 
<dd>Call stShortUsage (see below).</dd> 
<dt>PFAIL</dt> 
<dd>Call stShortUsage (see below) and terminate program execution with return code 1.</dd>
</dl>
<p>The following example shows some typical option definitions</p>
<pre>StOptDesc bindOptions[] = {
  { &quot;help&quot;,    PFAIL,        NULL,           NULL,         NULL },
  { &quot;trace&quot;,   PSWITCH|PSET, NULL,           &amp;atBindTrace, NULL },
  { &quot;since&quot;,   PCALL|PARG,   handleBaseline, NULL,         NULL },
  { &quot;version&quot;, PCALL,        printVersion,   NULL,         NULL },
  { NULL,      NULL,         NULL,           NULL,         NULL },
};<i></i></pre>
<p><i>stShortUsage</i> generates a short usage message from the given <i>optionList</i>. The message starts with the <i>programName</i> and lists all option in the option list. At the end, <i>extraText</i> is added, if given. The message is written to standard error.</p>
