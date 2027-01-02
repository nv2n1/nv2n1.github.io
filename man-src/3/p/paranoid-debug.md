---
title: "Paranoid::Debug(3)"
name: "paranoid-debug"
section: "3"
letter: "p"
url: "/docs/linux/man/3-paranoid-debug/"
description: "Paranoid::Debug – Trace message support for paranoid programs"
---

<p>Paranoid::Debug – Trace message support for paranoid programs</p> <h2>VERSION</h2>
<p>$Id: lib/Paranoid/Debug.pm, 2.10 2022/03/08 00:01:04 acorliss Exp $</p> <h2>SYNOPSIS</h2>
<pre><code>  use Paranoid::Debug;
  PDEBUG        = 1;
  PDMAXINDENT   = 40;
  PDPREFIX      = sub { scalar localtime };
  pdebug("starting program", PDEBUG1);
  foo();
  # New method
  sub foo {
    my $foo = shift;
    my @bar = shift;
    my $rv;
    subPreamble(PDEBUG1, '$@', $foo, @bar);
    # Miscellaneous code...
    pdebug("someting happened!", PDEBUG2);
    # More miscellaneous code...
    subPostamble(PDEBUG1, '$', $rv);
    return $rv;
  }
  # Old method
  sub foo {
    my $foo = shift;
    my @bar = shift;
    my $rv;
    pdebug('entering w/(%s)(%s)', PDEBUG1, $foo, @bar);
    pIn();
    # Miscellaneous code...
    pdebug("someting happened!", PDEBUG2);
    # More miscellaneous code...
    pOut();
    pdebug('leaving w/rv: %s', PDEBUG1, $rv);
    return $rv;
  }
  pderror("error msg");</code></pre><h2>DESCRIPTION</h2>
<p>The purpose of this module is to provide a useful framework to produce debugging output. With this module you can assign a level of detail to pdebug statements, and they'll only be displayed to STDERR when PDEBUG is set to that level or higher. This allows you to have your program produce varying levels of debugging output.</p>
<p>Using the <b>subPreamble</b> and <b>subPostamble</b> functions at the beginning and end of each function will cause debugging output to be indented appropriately so you can visually see the level of recursion.</p>
<p><b>NOTE:</b> All modules within the Paranoid framework use this module. Their debug levels range from 9 and up. You should use 1 - 8 for your own modules or code. PDEBUG1 - PDEBUG8 exists for those purposes.</p> <h2>IMPORT LISTS</h2>
<p>This module exports the following symbols by default:</p>

<pre>    PDEBUG pdebug pIn pOut subPreamble subPostamble PDEBUG1 .. PDEBUG8
</pre>
<p>The following specialized import lists also exist:</p>

<pre>    List        Members
    --------------------------------------------------------
    constants   PDEBUG1 PDEBUG2 PDEBUG3 PDEBUG4 PDEBUG5 
                PDEBUG6 PDEBUG7 PDEBUG8
    all         @defaults @constants 
                pderror PDPREFIX PDLEVEL1 PDLEVEL2 
                PDLEVEL3 PDLEVEL4 PDMAXINDENT
</pre> <h2>CONSTANTS</h2> <h3>PDEBUG1 .. PDEBUG8</h3>
<p>There are eight constants exported by default for use by developers that allow for up to eight levels of diagnostic output. None of these levels are used by internal <b>Paranoid</b> code, they are reserved for use by third parties.</p> <h3>PDLEVEL1 .. PDLEVEL4</h3>
<p>These constants are not intended for use by other modules, rather the exist for the internal debug levels used by all Paranoid::* modules. These levels are all higher than what PDEBUG* to allow the developer to have as much control over their verbosity as possible, but without the Paranoid diagnostics adding unwanted noise.</p> <h2>SUBROUTINES/METHODS</h2> <h3>PDEBUG</h3>
<p><b>PDEBUG</b> is an lvalue subroutine which is initially set to 0, but can be set to any positive integer. The higher the number the more pdebug statements are printed.</p> <h3>PDPREFIX</h3>
<pre>    PDPREFIX = sub {
        
        # Old default Prefix to use with debug messages looks like:
        #
        #   [PID - $dlevel] Subroutine:
        #
        my $caller      = shift;
        my $indentation = shift;
        my $oi          = $indentation;
        my $maxLevel    = PDMAXINDENT;
        my $prefix;
        # Cap indentation
        $indentation = $maxLevel if $indentation &gt; $maxLevel;
        # Construct the prefix
        $prefix = ' ' x $indentation . &quot;[$$-$oi] $caller: &quot;;
        return $prefix;
        };
</pre>
<p><b>PDPREFIX</b> is an lvalue subroutine that contains a code reference to a subroutine that returns an appropriate prefix for debug messages. The default subroutine prints an indented string (indented according to depth on the call stack) that prints the process PID, debug level, and the current routine/or method that <b>pdebug</b> was called in.</p> <h3>PDMAXINDENT</h3>
<p><b>PDMAXINDENT</b> is an lvalue subroutine which is initially set to 40, but can be set to any integer. This controls the max indentation of the debug messages. Obviously, it wouldn't help to indent a debug message by a hundred columns on an eighty column terminal just because your stack depth gets that deep.</p> <h3>pderror</h3>
<pre>  pderror(&quot;error msg&quot;);
</pre>
<p>This function prints the passed message to STDERR.</p> <h3>pdebug</h3>
<pre>  pdebug(&quot;debug statement&quot;, PDEBUG3);
  pdebug(&quot;debug statement: %s %2d %.3f&quot;, PDEBUG3, @values);
</pre>
<p>This function is called with one mandatory argument (the string to be printed), and an optional integer. This integer is compared against <b>PDEBUG</b> and the debug statement is printed if PDEBUG is equal to it or higher.</p>
<p>The return value is always the debug statement itself. This allows for a single statement to produce debug output and set variables. For instance:</p>

<pre>    Paranoid::ERROR = pdebug(&quot;Something bad happened!&quot;, PDEBUG3);
</pre>
<p>As an added benefit you can pass a printf template along with their values and they will be handled appropriately. String values passed as <b>undef</b> will be replaced with the literal string &quot;<i>undef</i>&quot;.</p>
<p>One deviation from printf allows you to specify a placeholder which can gobble up any number of extra arguments while still performing the &quot;<i>undef</i>&quot; substitution:</p>

<pre>    pdebug(&quot;I was passed these values: %s&quot;, 3, @values);
</pre> <h3>pIn</h3>
<pre>  pIn();
</pre>
<p>This function causes all subsequent pdebug messages to be indented by one additional space.</p> <h3>pOut</h3>
<pre>  pOut();
</pre>
<p>This function causes all subsequent pdebug messages to be indented by one less space.</p> <h3>subPreamble</h3>
<pre>    subPreamble(PDEBUG1, '$@', @_);
</pre>
<p>This function combines the functionality of pdebug and pIn to mark the entry point into a given function. It also provides a convenient summarization function to prevent logging overly long arguments to diagnostic output.</p>
<p>The second argument to this function would be essentially whatever a valid subroutine prototype would be for your function (see <i>Prototypes</i> in <b>perlsub</b>(3) for more examples). In addition to the standard prototypes, we also support <b>p</b> as a prototype. This is essentially the same as a scalar prototype, but instead of printing a summarized excerpt of its contents, it replaces all characters with <i>*</i> characters. Any argument containing sensitive information, such as passwords, etc, should use <b>p</b> instead of <b>$</b>.</p>
<p>Summarization is performed in the following manner: any scalar value (excluding references of any kind) that exceeds 20 characters gets truncated to 20 characters, and appended with the full number of bytes. Lists merely report how many elements in the array, and hashes list the number if key/value pairs in the hash. All other types are passed as-is.</p>
<p>Indentation is adjusted after the initial summarized message.</p> <h3>subPostamble</h3>
<pre>    subPostamble(PDEBUG1, '$', $rv);
</pre>
<p>This function works the same as subPreamble, but with indentation happening in reverse order. The prototype should reflect the prototype of the returned value, not the function arguments. Indentation is set back prior to the the summarized message is printed.</p> <h2>DEPENDENCIES</h2>
<dl> 
<dt>o</dt> 
<dd>Paranoid</dd> 
<dt>o</dt> 
<dd>Carp</dd>
</dl> <h2>BUGS AND LIMITATIONS</h2>
<p><b>pderror</b> (and by extension, <b>pdebug</b>) will generate errors if STDERR is closed elsewhere in the program.</p> <h2>AUTHOR</h2>
<p>Arthur Corliss (corliss@digitalmages.com)</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This software is free software. Similar to Perl, you can redistribute it and/or modify it under the terms of either:</p>

<pre>  a)     the GNU General Public License
         &lt;https://www.gnu.org/licenses/gpl-1.0.html&gt; as published by the 
         Free Software Foundation &lt;http://www.fsf.org/&gt;; either version 1
         &lt;https://www.gnu.org/licenses/gpl-1.0.html&gt;, or any later version
         &lt;https://www.gnu.org/licenses/license-list.html#GNUGPL&gt;, or
  b)     the Artistic License 2.0
         &lt;https://opensource.org/licenses/Artistic-2.0&gt;,
</pre>
<p>subject to the following additional term: No trademark rights to &quot;Paranoid&quot; have been or are conveyed under any of the above licenses. However, &quot;Paranoid&quot; may be used fairly to describe this unmodified software, in good faith, but not as a trademark.</p>
<p>(c) 2005 - 2020, Arthur Corliss (corliss@digitalmages.com) (tm) 2008 - 2020, Paranoid Inc. (www.paranoid.com)</p>
