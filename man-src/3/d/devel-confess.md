---
title: "Devel::Confess(3)"
name: "devel-confess"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-confess/"
description: "Devel::Confess – Include stack traces on all warnings and errors"
---

<p>Devel::Confess – Include stack traces on all warnings and errors</p> <h2>SYNOPSIS</h2>
<p>Use on the command line:</p><pre><code>  # Make every warning and error include a full stack trace
  perl -d:Confess script.pl
  # Also usable as a module
  perl -MDevel::Confess script.pl
  # display warnings in yellow and errors in red
  perl -d:Confess=color script.pl
  # set options by environment
  export DEVEL_CONFESS_OPTIONS='color dump'
  perl -d:Confess script.pl</code></pre><p>Can also be used inside a script:</p><pre><code>  use Devel::Confess;
  use Devel::Confess 'color';
  # disable stack traces
  no Devel::Confess;</code></pre><h2>DESCRIPTION</h2>
<p>This module is meant as a debugging aid. It can be used to make a script complain loudly with stack backtraces when warn()ing or die()ing. Unlike other similar modules (e.g. Carp::Always), stack traces will also be included when exception objects are thrown.</p>
<p>The stack traces are generated using Carp, and will work for all types of errors. Carp's &quot;carp&quot; and &quot;croak&quot; functions will also be made to include stack traces.</p>

<pre>  # it works for explicit die's and warn's
  $ perl -d:Confess -e 'sub f { die &quot;arghh&quot; }; sub g { f }; g'
  arghh at -e line 1.
          main::f() called at -e line 1
          main::g() called at -e line 1
  # it works for interpreter-thrown failures
  $ perl -d:Confess -w -e 'sub f { $a = shift; @a = @$a };' \
                                        -e 'sub g { f(undef) }; g'
  Use of uninitialized value $a in array dereference at -e line 1.
          main::f(undef) called at -e line 2
          main::g() called at -e line 2
</pre>
<p>Internally, this is implemented with $SIG{__WARN__} and $SIG{__DIE__} hooks.</p>
<p>Stack traces are also included if raw non-object references are thrown.</p>
<p>This module is compatible with all perl versions back to 5.6.2, without additional prerequisites. It contains workarounds for a number of bugs in the perl interpreter, some of which effect comparatively simpler modules, like Carp::Always.</p> <h2>METHODS</h2> <h3>import( @options )</h3>
<p>Enables stack traces and sets options. A list of options to enable can be passed in. Prefixing the options with &quot;no_&quot; will disable them.</p>
<dl> 
<dt>&quot;objects&quot;</dt> 
<dd>Enable attaching stack traces to exception objects. Enabled by default.</dd> 
<dt>&quot;builtin&quot;</dt> 
<dd>Load the Devel::Confess::Builtin module to use built in stack traces on supported exception types. Disabled by default.</dd> 
<dt>&quot;dump&quot;</dt> 
<dd>Dumps the contents of references in arguments in stack trace, instead of only showing their stringified version. Also causes exceptions that are non-object references and objects without string overloads to be dumped if being displayed. Shows up to three references deep. Disabled by default.</dd> 
<dt>&quot;dump0&quot;, &quot;dump1&quot;, &quot;dump2&quot;, etc</dt> 
<dd>The same as the dump option, but with a different max depth to dump. A depth of 0 is treated as infinite.</dd> 
<dt>&quot;color&quot;</dt> 
<dd>Colorizes error messages in red and warnings in yellow. Disabled by default.</dd> 
<dt>&quot;source&quot;</dt> 
<dd>Includes a snippet of the source for each level of the stack trace. Disabled by default.</dd> 
<dt>&quot;source0&quot;, &quot;source1&quot;, &quot;source2&quot;, etc</dt> 
<dd>Enables source display, but with a specified number of lines of context to show. Context of 0 will show the entire source of the files.</dd> 
<dt>&quot;evalsource&quot;</dt> 
<dd>Similar to the source option, but only shows includes source for string evals. Useful for seeing the results of code generation. Disabled by default. Overrides the source option.</dd> 
<dt>&quot;evalsource0&quot;, &quot;evalsource1&quot;, &quot;evalsource2&quot;, etc</dt> 
<dd>Enables eval source display, but with a specified number of lines of context to show. Context of 0 will show the entire source of the evals.</dd> 
<dt>&quot;better_names&quot;</dt> 
<dd>Use more informative names to string evals and anonymous subs in stack traces. Enabled by default.</dd> 
<dt>&quot;errors&quot;</dt> 
<dd>Add stack traces to errors. Enabled by default.</dd> 
<dt>&quot;warnings&quot;</dt> 
<dd>Add stack traces to warnings. Enabled by default.</dd>
</dl>
<p>The default options can be changed by setting the &quot;DEVEL_CONFESS_OPTIONS&quot; environment variable to a space separated list of options.</p> <h2>CONFIGURATION</h2> <h3>%Devel::Confess::NoTrace</h3>
<p>Classes or roles added to this hash will not have stack traces attached to them. This is useful for exception classes that provide their own stack traces, or classes that don't cope well with being re-blessed. If Devel::Confess::Builtin is loaded, it will automatically add its supported exception types to this hash.</p>
<p>Default Entries:</p>
<dl> 
<dt>Throwable::Error</dt> 
<dd>Provides a stack trace</dd> 
<dt>Moose::Error::Default</dt> 
<dd>Provides a stack trace</dd>
</dl> <h2>ACKNOWLEDGMENTS</h2>
<p>The idea and parts of the code and documentation are taken from Carp::Always.</p> <h2>SEE ALSO</h2>
<ul> <li>Carp::Always</li> <li>Carp</li> <li>Acme::JavaTrace and Devel::SimpleTrace</li> <li>Carp::Always::Color</li> <li>Carp::Source::Always</li> <li>Carp::Always::Dump</li>
</ul> <h2>CAVEATS</h2>
<p>This module uses several ugly tricks to do its work and surely has bugs.</p>
<ul> <li>This module uses $SIG{__WARN__} and $SIG{__DIE__} to accomplish its goal, and thus may not play well with other modules that try to use these hooks. Significant effort has gone into making this work as well as possible, but global variables like these can never be fully encapsulated.</li> <li>To provide stack traces on exception objects, this module re-blesses the exception objects into a generated class. While it tries to have the smallest effect it can, some things cannot be worked around. In particular, ref($exception) will return a different value than may be expected. Any module that relies on the specific return value from &quot;ref&quot; like already has bugs though.</li>
</ul> <h2>SUPPORT</h2>
<p>Please report bugs via CPAN RT &lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Devel-Confess&gt;.</p> <h2>AUTHORS</h2>
<dl> 
<dt>•</dt> 
<dd>Graham Knop &lt;haarg@haarg.org&gt;</dd>
</dl> <h2>CONTRIBUTORS</h2>
<dl> 
<dt>•</dt> 
<dd>Adriano Ferreira &lt;ferreira@cpan.org&gt;</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2013 the &quot;AUTHORS&quot; and &quot;CONTRIBUTORS&quot; as listed above.</p> <h2>LICENSE</h2>
<p>This library is free software and may be distributed under the same terms as perl itself. See &lt;http://dev.perl.org/licenses/&gt;.</p>
