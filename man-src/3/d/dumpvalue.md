---
title: "Dumpvalue(3)"
name: "dumpvalue"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dumpvalue/"
description: "Dumpvalue – provides screen dump of Perl data."
---

<p>Dumpvalue – provides screen dump of Perl data.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Dumpvalue;
  my $dumper = Dumpvalue-&gt;new;
  $dumper-&gt;set(globPrint =&gt; 1);
  $dumper-&gt;dumpValue(\*::);
  $dumper-&gt;dumpvars('main');
  my $dump = $dumper-&gt;stringify($some_value);</code></pre><h2>DESCRIPTION</h2> <h3>Creation</h3>
<p>A new dumper is created by a call</p>

<pre>  $d = Dumpvalue-&gt;new(option1 =&gt; value1, option2 =&gt; value2)
</pre>
<p>Recognized options:</p>
<dl> 
<dt>&quot;arrayDepth&quot;, &quot;hashDepth&quot;</dt> 
<dd>Print only first N elements of arrays and hashes. If false, prints all the elements.</dd> 
<dt>&quot;compactDump&quot;, &quot;veryCompact&quot;</dt> 
<dd>Change style of array and hash dump. If true, short array may be printed on one line.</dd> 
<dt>&quot;globPrint&quot;</dt> 
<dd>Whether to print contents of globs.</dd> 
<dt>&quot;dumpDBFiles&quot;</dt> 
<dd>Dump arrays holding contents of debugged files.</dd> 
<dt>&quot;dumpPackages&quot;</dt> 
<dd>Dump symbol tables of packages.</dd> 
<dt>&quot;dumpReused&quot;</dt> 
<dd>Dump contents of &quot;reused&quot; addresses.</dd> 
<dt>&quot;tick&quot;, &quot;quoteHighBit&quot;, &quot;printUndef&quot;</dt> 
<dd>Change style of string dump. Default value of &quot;tick&quot; is &quot;auto&quot;, one can enable either double-quotish dump, or single-quotish by setting it to &quot;&quot;&quot; or &quot;'&quot;. By default, characters with high bit set are printed <i>as is</i>. If &quot;quoteHighBit&quot; is set, they will be quoted.</dd> 
<dt>&quot;usageOnly&quot;</dt> 
<dd>rudimentary per-package memory usage dump. If set, &quot;dumpvars&quot; calculates total size of strings in variables in the package.</dd> 
<dt>unctrl</dt> 
<dd>Changes the style of printout of strings. Possible values are &quot;unctrl&quot; and &quot;quote&quot;.</dd> 
<dt>subdump</dt> 
<dd>Whether to try to find the subroutine name given the reference.</dd> 
<dt>bareStringify</dt> 
<dd>Whether to write the non-overloaded form of the stringify-overloaded objects.</dd> 
<dt>quoteHighBit</dt> 
<dd>Whether to print chars with high bit set in binary or &quot;as is&quot;.</dd> 
<dt>stopDbSignal</dt> 
<dd>Whether to abort printing if debugger signal flag is raised.</dd>
</dl>
<p>Later in the life of the object the methods may be queries with <b>get()</b> method and <b>set()</b> method (which accept multiple arguments).</p> <h3>Methods</h3>
<dl> 
<dt>dumpValue</dt> 
<dd> <pre>  $dumper-&gt;dumpValue($value);
  $dumper-&gt;dumpValue([$value1, $value2]);
    </pre> <p>Prints a dump to the currently selected filehandle.</p> </dd> 
<dt>dumpValues</dt> 
<dd> <pre>  $dumper-&gt;dumpValues($value1, $value2);
    </pre> <p>Same as &quot;$dumper-&gt;dumpValue([$value1, $value2]);&quot;.</p> </dd> 
<dt>stringify</dt> 
<dd> <pre>  my $dump = $dumper-&gt;stringify($value [,$noticks] );
    </pre> <p>Returns the dump of a single scalar without printing. If the second argument is true, the return value does not contain enclosing ticks. Does not handle data structures.</p> </dd> 
<dt>dumpvars</dt> 
<dd> <pre>  $dumper-&gt;dumpvars('my_package');
  $dumper-&gt;dumpvars('my_package', 'foo', '~bar$', '!......');
    </pre> <p>The optional arguments are considered as literal strings unless they start with &quot;~&quot; or &quot;!&quot;, in which case they are interpreted as regular expressions (possibly negated).</p> <p>The second example prints entries with names &quot;foo&quot;, and also entries with names which ends on &quot;bar&quot;, or are shorter than 5 chars.</p> </dd> 
<dt>set_quote</dt> 
<dd> <pre>  $d-&gt;set_quote('&quot;');
    </pre> <p>Sets &quot;tick&quot; and &quot;unctrl&quot; options to suitable values for printout with the given quote char. Possible values are &quot;auto&quot;, &quot;'&quot; and &quot;&quot;&quot;.</p> </dd> 
<dt>set_unctrl</dt> 
<dd> <pre>  $d-&gt;set_unctrl('unctrl');
    </pre> <p>Sets &quot;unctrl&quot; option with checking for an invalid argument. Possible values are &quot;unctrl&quot; and &quot;quote&quot;.</p> </dd> 
<dt>compactDump</dt> 
<dd> <pre>  $d-&gt;compactDump(1);
    </pre> <p>Sets &quot;compactDump&quot; option. If the value is 1, sets to a reasonable big number.</p> </dd> 
<dt>veryCompact</dt> 
<dd> <pre>  $d-&gt;veryCompact(1);
    </pre> <p>Sets &quot;compactDump&quot; and &quot;veryCompact&quot; options simultaneously.</p> </dd> 
<dt>set</dt> 
<dd> <pre>  $d-&gt;set(option1 =&gt; value1, option2 =&gt; value2);
    </pre> </dd> 
<dt>get</dt> 
<dd> <pre>  @values = $d-&gt;get('option1', 'option2');
    </pre> </dd>
</dl>
