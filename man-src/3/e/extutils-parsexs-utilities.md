---
title: "ExtUtils::ParseXS::Utilities(3)"
name: "extutils-parsexs-utilities"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-parsexs-utilities/"
description: "ExtUtils::ParseXS::Utilities – Subroutines used with ExtUtils::ParseXS"
---

<p>ExtUtils::ParseXS::Utilities – Subroutines used with ExtUtils::ParseXS</p> <h2>SYNOPSIS</h2>
<pre><code>  use ExtUtils::ParseXS::Utilities qw(
    standard_typemap_locations
    trim_whitespace
    C_string
    valid_proto_string
    process_typemaps
    map_type
    standard_XS_defs
    analyze_preprocessor_statement
    set_cond
    Warn
    blurt
    death
    check_conditional_preprocessor_statements
    escape_file_for_line_directive
    report_typemap_failure
  );</code></pre><h2>SUBROUTINES</h2>
<p>The following functions are not considered to be part of the public interface. They are documented here for the benefit of future maintainers of this module.</p> <h3>standard_typemap_locations()</h3>
<ul> <li>Purpose <p>Provide a list of filepaths where <i>typemap</i> files may be found. The filepaths -- relative paths to files (not just directory paths) -- appear in this list in lowest-to-highest priority.</p> <p>The highest priority is to look in the current directory.</p>  <pre>  'typemap'
    </pre> <p>The second and third highest priorities are to look in the parent of the current directory and a directory called <i>lib/ExtUtils</i> underneath the parent directory.</p>  <pre>  '../typemap',
  '../lib/ExtUtils/typemap',
    </pre> <p>The fourth through ninth highest priorities are to look in the corresponding grandparent, great-grandparent and great-great-grandparent directories.</p>  <pre>  '../../typemap',
  '../../lib/ExtUtils/typemap',
  '../../../typemap',
  '../../../lib/ExtUtils/typemap',
  '../../../../typemap',
  '../../../../lib/ExtUtils/typemap',
    </pre> <p>The tenth and subsequent priorities are to look in directories named <i>ExtUtils</i> which are subdirectories of directories found in @INC -- <i>provided</i> a file named <i>typemap</i> actually exists in such a directory. Example:</p>  <pre>  '/usr/local/lib/perl5/5.10.1/ExtUtils/typemap',
    </pre> <p>However, these filepaths appear in the list returned by standard_typemap_locations() in reverse order, <i>i.e.</i>, lowest-to-highest.</p>  <pre>  '/usr/local/lib/perl5/5.10.1/ExtUtils/typemap',
  '../../../../lib/ExtUtils/typemap',
  '../../../../typemap',
  '../../../lib/ExtUtils/typemap',
  '../../../typemap',
  '../../lib/ExtUtils/typemap',
  '../../typemap',
  '../lib/ExtUtils/typemap',
  '../typemap',
  'typemap'
    </pre> </li> <li>Arguments  <pre>  my @stl = standard_typemap_locations( \@INC );
    </pre> <p>Reference to @INC.</p> </li> <li>Return Value <p>Array holding list of directories to be searched for <i>typemap</i> files.</p> </li>
</ul> <h3>trim_whitespace()</h3>
<ul> <li>Purpose <p>Perform an in-place trimming of leading and trailing whitespace from the first argument provided to the function.</p> </li> <li>Argument  <pre>  trim_whitespace($arg);
    </pre> </li> <li>Return Value <p>None. Remember: this is an <i>in-place</i> modification of the argument.</p> </li>
</ul> <h3>C_string()</h3>
<ul> <li>Purpose <p>Escape backslashes (&quot;\&quot;) in prototype strings.</p> </li> <li>Arguments  <pre>      $ProtoThisXSUB = C_string($_);
    </pre> <p>String needing escaping.</p> </li> <li>Return Value <p>Properly escaped string.</p> </li>
</ul> <h3>valid_proto_string()</h3>
<ul> <li>Purpose <p>Validate prototype string.</p> </li> <li>Arguments <p>String needing checking.</p> </li> <li>Return Value <p>Upon success, returns the same string passed as argument.</p> <p>Upon failure, returns 0.</p> </li>
</ul> <h3>process_typemaps()</h3>
<ul> <li>Purpose <p>Process all typemap files.</p> </li> <li>Arguments  <pre>  my $typemaps_object = process_typemaps( $args{typemap}, $pwd );
    </pre> <p>List of two elements: &quot;typemap&quot; element from %args; current working directory.</p> </li> <li>Return Value <p>Upon success, returns an ExtUtils::Typemaps object.</p> </li>
</ul> <h3>&quot;map_type($self, $type, $varname)&quot;</h3>
<p>Returns a mapped version of the C type $type. In particular, it converts &quot;Foo::bar&quot; to &quot;Foo__bar&quot;, converts the special &quot;array(type,n)&quot; into &quot;type *&quot;, and inserts $varname (if present) into any function pointer type. So &quot;...(*)...&quot; becomes &quot;...(* foo)...&quot;.</p> <h3>standard_XS_defs()</h3>
<ul> <li>Purpose <p>Writes to the &quot;.c&quot; output file certain preprocessor directives and function headers needed in all such files.</p> </li> <li>Arguments <p>None.</p> </li> <li>Return Value <p>Returns true.</p> </li>
</ul> <h3>analyze_preprocessor_statement()</h3>
<ul> <li>Purpose <p>Process a CPP conditional line (&quot;#if&quot; etc), to keep track of conditional nesting. In particular, it updates &quot;@{$self-&gt;{XS_parse_stack}}&quot; which contains the current list of nested conditions, and &quot;$self-&gt;{XS_parse_stack_top_if_idx}&quot; which indicates the most recent &quot;if&quot; in that stack. So an &quot;#if&quot; pushes, an &quot;#endif&quot; pops, an &quot;#else&quot; modifies etc. Each element is a hash of the form:</p>  <pre>  {
    type      =&gt; 'if',
    varname   =&gt; 'XSubPPtmpAAAA', # maintained by caller
                  # XS functions defined within this branch of the
                  # conditional (maintained by caller)
    functions =&gt;  {
                    'Foo::Bar::baz' =&gt; 1,
                    ...
                  }
                  # XS functions seen within any previous branch
    other_functions =&gt; {... }
    </pre> <p>It also updates &quot;$self-&gt;{bootcode_early}&quot; and &quot;$self-&gt;{bootcode_late}&quot; with extra CPP directives.</p> </li> <li>Arguments  <pre>      $self-&gt;analyze_preprocessor_statement($statement);
    </pre> </li>
</ul> <h3>set_cond()</h3>
<ul> <li>Purpose <p>Return a string containing a snippet of C code which tests for the 'wrong number of arguments passed' condition, depending on whether there are default arguments or ellipsis.</p> </li> <li>Arguments <p>&quot;ellipsis&quot; true if the xsub's signature has a trailing &quot;, ...&quot;.</p> <p>$min_args the smallest number of args which may be passed.</p> <p>$num_args the number of parameters in the signature.</p> </li> <li>Return Value <p>The text of a short C code snippet.</p> </li>
</ul> <h3>current_line_number()</h3>
<ul> <li>Purpose <p>Figures out the current line number in the XS file.</p> </li> <li>Arguments <p>$self</p> </li> <li>Return Value <p>The current line number.</p> </li>
</ul> <h3>Error handling methods</h3>
<p>There are four main methods for reporting warnings and errors.</p>
<dl> 
<dt>&quot;$self-&gt;Warn(@messages)&quot;</dt> 
<dd>This is equivalent to:  <pre>  warn &quot;@messages in foo.xs, line 123\n&quot;;
    </pre> <p>The file and line number are based on the file currently being parsed. It is intended for use where you wish to warn, but can continue parsing and still generate a correct C output file.</p> </dd> 
<dt>&quot;$self-&gt;blurt(@messages)&quot;</dt> 
<dd>This is equivalent to &quot;Warn&quot;, except that it also increments the internal error count (which can be retrieved with report_error_count()). It is used to report an error, but where parsing can continue (so typically for a semantic error rather than a syntax error). It is expected that the caller will eventually signal failure in some fashion. For example, &quot;xsubpp&quot; has this as its last line:  <pre>  exit($self-&gt;report_error_count() ? 1 : 0);
    </pre> </dd> 
<dt>&quot;$self-&gt;death(@messages)&quot;</dt> 
<dd>This normally equivalent to:  <pre>  $self-&gt;Warn(@messages);
  exit(1);
    </pre> <p>It is used for something like a syntax error, where parsing can't continue. However, this is inconvenient for testing purposes, as the error can't be trapped. So if $self is created with the &quot;die_on_error&quot; flag, or if $ExtUtils::ParseXS::DIE_ON_ERROR is true when <b>process_file()</b> is called, then instead it will <b>die()</b> with that message.</p> </dd> 
<dt>&quot;$self-&gt;WarnHint(@messages, $hints)&quot;</dt> 
<dd>This is a more obscure twin to &quot;Warn&quot;, which does the same as &quot;Warn&quot;, but afterwards, outputs any lines contained in the $hints string, with each line wrapped in parentheses. For example:  <pre>  $self-&gt;WarnHint(@messages,
    &quot;Have you set the foo switch?\nSee the manual for further info&quot;);
    </pre> </dd>
</dl> <h3>check_conditional_preprocessor_statements()</h3>
<ul> <li>Purpose <p>Warn if the lines in &quot;@{ $self-&gt;{line} }&quot; don't have balanced &quot;#if&quot;, &quot;endif&quot; etc.</p> </li> <li>Arguments <p>None</p> </li> <li>Return Value <p>None</p> </li>
</ul> <h3>escape_file_for_line_directive()</h3>
<ul> <li>Purpose <p>Escapes a given code source name (typically a file name but can also be a command that was read from) so that double-quotes and backslashes are escaped.</p> </li> <li>Arguments <p>A string.</p> </li> <li>Return Value <p>A string with escapes for double-quotes and backslashes.</p> </li>
</ul> <h3>&quot;report_typemap_failure&quot;</h3>
<ul> <li>Purpose <p>Do error reporting for missing typemaps.</p> </li> <li>Arguments <p>The &quot;ExtUtils::ParseXS&quot; object.</p> <p>An &quot;ExtUtils::Typemaps&quot; object.</p> <p>The string that represents the C type that was not found in the typemap.</p> <p>Optionally, the string &quot;death&quot; or &quot;blurt&quot; to choose whether the error is immediately fatal or not. Default: &quot;blurt&quot;</p> </li> <li>Return Value <p>Returns nothing. Depending on the arguments, this may call &quot;death&quot; or &quot;blurt&quot;, the former of which is fatal.</p> </li>
</ul>
