---
title: "wml_p1_ipp(1)"
name: "wml_p1_ipp"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wml_p1_ipp/"
description: "ipp – Include Pre-Processor"
---

<p>ipp – Include Pre-Processor</p> <h2>SYNOPSIS</h2>
<pre><code>ipp [-D name=value] [-S includedir] [-I includedir] [-s includefile] [-i includefile] [-M options] [-P path] [-m mapfile] [-N nosynclines] [-o outputfile] [-v] inputfile ...</code></pre><h2>DESCRIPTION</h2>
<p>The <i>ipp</i> program reads all <i>inputfile</i>s and recursively expands all</p>

<pre>  #include 'file'
  #include &quot;file&quot;
  #include &lt;file&gt;
</pre>
<p>directives by substituting the directive with the contents of the file. The output is send to <i>stdout</i> or to <i>outputfile</i>. The files are searched according to the following scheme:</p>
<dl> 
<dt><b>#include 'file'</b></dt> 
<dd>The file is searched in the current working directory <b>only</b>. Use this to force the loading of a local file.</dd> 
<dt><b>#include &quot;file&quot;</b></dt> 
<dd>The file is searched in all directories given by the <b>-I</b> option in the right-to-left order they are specified on the command line. Note that a <b>-I .</b> implicit option is automatically appended to command-line options, then files are first searched in current directory.</dd> 
<dt><b>#include &lt;file&gt;</b></dt> 
<dd>First the file is searched in the system wide &quot;ipp&quot; include directory specified with the <b>-S</b> option. Second if it was not not found there it is searched for in all directories given by the <b>-I</b> option.</dd>
</dl>
<p>And it provides eight additional features:</p> <h3><b>Using Wildcards</b></h3>
<p>These characters have a special meaning in filenames:</p>
<dl> 
<dt>&quot;*&quot; Matches any string, including the null string.</dt> 
 
<dt>&quot;?&quot; Matches any single character.</dt> 
 
<dt>&quot;[...]&quot; Like bracketed expressions in regexps, matches any of the enclosed characters.</dt> 

</dl>
<p>If you want to include all your templates, you may write</p>

<pre>  #include &quot;*.tmpl&quot;
</pre>
<p>With the following parameters you can control the order and the number of included files using the <b>#include 'pattern'</b> directive:</p>
<dl> 
<dt>&quot;IPP_SORT=<i>scheme</i>&quot; Specify a sort criterion to include files. There are actually 3 different criteria : date (files are sorted according to their last modification time), name (this is the default) and numeric (filenames are sorted numerically).</dt> 
 
<dt>&quot;IPP_REVERSE=<i>scheme</i>&quot; As above, but resulting list of filenames is sorted in reverse order.</dt> 
 
<dt>&quot;IPP_MAX=<i>nmax</i>&quot; Only <i>nmax</i> files are included.</dt> 

</dl>
<p>If you want to include the 5 newest include files of the news directory with file names like &quot;20000131.inc&quot;, you may write:</p>

<pre>  #include 'news/*.inc' IPP_REVERSE IPP_MAX=5
</pre>
<p>In the files included with the &quot;#include 'pattern'&quot; directive, the following variables are set and can be read using &quot;$(name)&quot;:</p>
<dl> 
<dt>&quot;IPP_THIS&quot; the full name of the included source file including path and extension</dt> 
 
<dt>&quot;IPP_PREV&quot; the full name of the previous included file, unset in the first file</dt> 
 
<dt>&quot;IPP_NEXT&quot; the full name of the next included file, unset in the last file</dt> 

</dl>
<p>Keep in mind that a directive without wildcards does not set these variables.</p> <h3><b>Special `Use' Variant</b></h3>
<p>In analogon to Perl's &quot;use&quot; statement, <i>ipp</i> provides a special variant of &quot;#include&quot;:</p>

<pre>   #use type::category::file
</pre>
<p>This internally is equivalent to the directive</p>

<pre>   #include &lt;category/file.type&gt;
</pre>
<p>plus the special semantic that the include file is included (=used) only once, i.e. multiple inclusion is automatically avoided. In other words</p>

<pre>   #include 'file'
   #include 'file'
   #use 'file'
   #use 'file'
</pre>
<p>results in three inclusions of 'file'. Two from the &quot;#include&quot;'s and only once from the &quot;#use&quot; directives.</p> <h3><b>Special `Depends' Variant</b></h3>
<p>You can easily write fragments of Makefiles with the <b>-M</b> flag (see below) to keep tracks of which files the output file depends on, When &quot;ipp&quot; is invoked as a piece of &quot;WML&quot;, the final output file may depend on other files. You can tell &quot;ipp&quot; about these hidden dependencies by using the &quot;#depends&quot; variant , e.g.</p>

<pre>  #depends 'foo.dat'
  #depends &quot;*/*.dat&quot;
  #depends &lt;file&gt;
</pre>
<p>The contents of the file is not inserted, only information about dependencies are updated.</p> <h3><b>Input Line Synchronization</b></h3>
<p>All include commands insert some special stuff to help &quot;WML&quot; keeping track of input line numbers. This feature may be disabled by appending the string &quot;IPP_NOSYNCLINES&quot; to the &quot;#include&quot; (or its variants) command. See also the &quot;-N&quot; flag.</p> <h3><b>Include Variables</b></h3>
<p>You can add</p>

<pre>   name[=value]
</pre>
<p>pairs at the end of &quot;#include&quot; (and &quot;#use&quot;) directives to let &quot;$(name)&quot; interpolate to &quot;value&quot; (or 1 if &quot;=value&quot; is missing) in this include file and all its recursively included files.</p>
<p>There are the following forms of the &quot;$(name)&quot; syntax, similar to the functionality any Bourne Shell provides:</p>
<dl> 
<dt>o <b>&quot;$(name)&quot;</b><b></b></dt> 
<dd>`Use Only Value': The standard interpolation.  <pre> if (exists(name))
     expandto(valueof(name))
 else
     expandto(&quot;&quot;)
    </pre> </dd> 
<dt>o <b>&quot;$(name=string)&quot;</b><b></b></dt> 
<dd>`Assign Value': Set a variable.  <pre> name := string
    </pre> </dd> 
<dt>o <b>&quot;$(name:-string)&quot;</b><b></b></dt> 
<dd>`Use Default String': The standard interpolation with a default value.  <pre> if (exists(name))
     expandto(valueof(name))
 else
     expandto(string)
    </pre> </dd> 
<dt>o <b>&quot;$(name:=string)&quot;</b><b></b></dt> 
<dd>`Use Default String and Assign': The standard interpolation with a default value and additional assignment for later use.  <pre> if (exists(name))
     expandto(valueof(name))
 else
     expandto(string)
     name := string
    </pre> </dd> 
<dt>o <b>&quot;$(name:+string)&quot;</b><b></b></dt> 
<dd>`Use Alternate String'. The replacement interpolation.  <pre> if (exists(name))
     expandto(string)
 else
     expandto(&quot;&quot;)
    </pre> </dd> 
<dt>o <b>&quot;$(name:*string)&quot;</b><b></b></dt> 
<dd>`Use Negative Alternate String'. The replacement interpolation with negated logic.  <pre> if (exists(name))
     expandto(&quot;&quot;)
 else
     expandto(string)
    </pre> </dd> 
<dt>o <b>&quot;$(name:?string)&quot;</b><b></b></dt> 
<dd>`Indicate Error If Unset'. The error message interpolation. This can also be used in conjunction with the above variants.  <pre> if (exists(name))
     expandto(valueof(name))
 else
     Error(string)
    </pre> </dd>
</dl>
<p>Previous constructs may be nested when variable expansion contains no parenthesis. You may for instance need these forms:</p>
<p>`Set a variable if unset'.</p>

<pre>  $(var=$(var:-string))
</pre>
<p>`Redefine a variable if it is already set.'</p>

<pre>  $(var=$(var:+string))
</pre>
<p>Notice that nested expressions are not handled as shells do. In shells expressions are treated from left to right, whereas &quot;ipp&quot; treat inner expressions first. With this example below</p>

<pre>  $(foo=bar)
  $(foo:-$(foo=quux))
</pre>
<p>Bourne shells will show &quot;bar&quot; whereas &quot;ipp&quot; will print &quot;quux&quot;.</p>
<p>It is also possible to undefine a variable. To do so, assign an empty value to this variable, e.g.</p>

<pre>  $(foo=)
</pre>
<p>Notice the possibility to do simple If-Then-Else constructs:</p>

<pre>  $(foo:+string_when_set)$(foo:*string_when_not_set)
</pre>
<p>This is equivalent to the following pseudo-code:</p>

<pre>  if (exists(foo))
      expandto(string_when_set)
  else
      expandto(string_when_not_set)
</pre> <h3><b>Implicit IPP Variables</b></h3>
<p>The strings &quot;__FILE__&quot; and &quot;__LINE__&quot; are always substituted by the currently processed include file and the current line number.</p> <h3><b>Comments</b></h3>
<p>IPP provides support for up-to-end-of-line comments. This type of comment is like the one found in Bourne-Shell or Perl, i.e. any line which starts with a sharp symbol (`&quot;#&quot;') is entirely (i.e. including the newline at the end) removed from the input. Additionally these lines can have whitespaces in front of the sharp symbol. When you really need a sharp symbol at the start of a line you can use &quot;\#&quot;, i.e. prefix it with an escaping backslash.</p> <h3><b>End-Of-File Stopping</b></h3>
<p>It stops processing the current include file when a line containing just</p>

<pre>  __END__
</pre>
<p>occurs. Use this to append POD documents to include files for documentation purposes as in Perl. You can use &quot;__END__&quot; in constructs like &quot;$(SHORTENING:+__END__)&quot;, so that the processing is only stopped when the variable SHORTENING is set.</p> <h3><b>End-Of-Line Continuation</b></h3>
<p>It removes all occurrences of the pattern</p>

<pre>  \&lt;whitespace&gt;*&lt;newline&gt;&lt;whitespace&gt;*
</pre>
<p>Use this to let one or more lines to be concatenated.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-D</b> <i>name</i><b>=</b><i>value</i></dt> 
<dd>Defines a variable the for the initial <i>inputfile</i> the same way you define ones with the <b>#include</b> for include files. The variable can be interpolated via &quot;$(name)&quot; in all files.</dd> 
<dt><b>-S</b> <i>includedir</i></dt> 
<dd>Adds a system wide include directory. You can use this option more than once. The files are searched in right-to-left order.</dd> 
<dt><b>-I</b> <i>includedir</i></dt> 
<dd>This adds an entry to the include path where include files are searched for. You can use this option more than once. The files are searched in right-to-left order. The current working directory is always appended as the last directory to this list, and so is searched first.</dd> 
<dt><b>-s</b> <i>includefile</i></dt> 
<dd>Pre-load a particular include file, i.e. virtually adds a  <pre>  #include &lt;includefile&gt;
    </pre> <p>in front of <i>inputfile</i>. Use this to automatically load default system include files. You can also use the syntax &quot;type::category::file&quot; which leads to a virtually added</p>  <pre>  #include &lt;category/file.type&gt;
    </pre> </dd> 
<dt><b>-i</b> <i>includefile</i></dt> 
<dd>Pre-loads a particular include file, i.e. virtually adds a  <pre>  #include &quot;includefile&quot;
    </pre> <p>in front of <i>inputfile</i>. Use this to automatically load default user include files. You can also use the syntax &quot;type::category::file&quot; which leads to a virtually added</p>  <pre>  #include &quot;category/file.type&quot;
    </pre> </dd> 
<dt><b>-M</b> <i>options</i></dt> 
<dd>Output a rule suitable for `make' describing the dependencies of each output file, as `gcc' does. It has only sense when the <b>-o</b> option is used. <p>The <b>D</b> flag option writes the rule to a dependency file. The name of this file is obtained by replacing the suffix of the output file by &quot;.d&quot;.</p> <p>The <b>M</b> flag option deletes the system files from the list of dependencies.</p> </dd> 
<dt><b>-P</b> <i>path</i></dt> 
<dd>This sets up one or more prolog program <i>path</i> which are applied to each single input file just before real processing starts. Use this to pre-process the data. Each program receives the data to act on as STDIN and has to produce the filtered data on STDOUT.</dd> 
<dt><b>-m</b> <i>mapfile</i></dt> 
<dd>This adds an entry to the list of mapfiles where a mapping between obsolete include file names and current ones can be found. You can use this option more than once. The mapfiles can contain the following lines:  <pre>   #  comment line
   &lt;blank line&gt;
   &lt;oldname&gt;[,&lt;oldname&gt;] &lt;newname&gt; \[S|W|E: &lt;text&gt;\]
    </pre> <p>Example:</p>  <pre>   &lt;std/headfoot.wml&gt;,wml::std::headfoot wml::OBSOLETE::std::headfoot [S]
    </pre> </dd> 
<dt><b>-N</b> <i>nosynclines</i></dt> 
<dd>By default, WML inserts some instructions to synchronize line numbers, which are then interpreted in passes 2 and 3. This option disables this feature.</dd> 
<dt><b>-o</b> <i>outputfile</i></dt> 
<dd>This redirects the output to <i>outputfile</i>. Usually the output will be send to &quot;stdout&quot; if no such option is specified or <i>outputfile</i> is &quot;&quot;-&quot;&quot;.</dd> 
<dt><b>-v</b></dt> 
<dd>This sets verbose mode where some processing information will be given on the console.</dd>
</dl> <h2>AUTHORS</h2>
<pre> Ralf S. Engelschall
 rse@engelschall.com
 www.engelschall.com
 Denis Barbier
 barbier@engelschall.com
</pre>
