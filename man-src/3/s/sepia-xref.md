---
title: "Sepia::Xref(3)"
name: "sepia-xref"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sepia-xref/"
description: "Sepia::Xref – Generates cross reference database for use by Perl programs."
---

<p>Sepia::Xref – Generates cross reference database for use by Perl programs.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sepia::Xref qw(rebuild defs callers);
    rebuild;
    for (defs 'foo') {
        printf "%s:%d: sub %s\::foo() defined\n", @{$_}[0..2];
    }
    for (callers 'foo') {
        printf "%s:%d: sub foo() called by %s\::%s().\n", @{$_}[0..3];
    }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sepia::Xref&quot; is intended as a programmatic interface to the information supplied by B::Xref. It is intended to be a component for interactive Perl development, with other packages providing a friendly interface to the raw information it extracts. &quot;B::Xref&quot; could be seen as an example of this sort of user-level tool, if it weren't for the fact that this module was created later, and stole most of its code.</p> <h3>Variables</h3>
<dl> 
<dt>%call</dt> 
<dd>A map of subs to call locations and callers</dd> 
<dt>%callby</dt> 
<dd>A map of subs to subs called.</dd> 
<dt>%var_use</dt> 
<dd>A map of global/package variables to uses.</dd> 
<dt>%var_def</dt> 
<dd>A map of global/package variables to definitions (usually empty, since it only picks up local (...) declarations.</dd>
</dl> <h3>Functions</h3>
<dl> 
<dt>&quot;guess_module_file($pack, $ofile)&quot;</dt> 
<dd>XXX: it turns out that rooting around trying to figure out the file ourselves is more reliable than what we grab from the op. Are we doing this wrong?</dd> 
<dt>rebuild()</dt> 
<dd>Rebuild the Xref database.</dd> 
<dt>&quot;forget($func [, $mod])&quot;</dt> 
<dd>Forget that $func was defined.</dd> 
<dt>&quot;redefined($func [, $pack])&quot;</dt> 
<dd>Recompute xref info for $func, or &quot;$pack::$func&quot; if $pack given.</dd> 
<dt>callers($func)</dt> 
<dd>List callers of $func.</dd> 
<dt>callees($func)</dt> 
<dd>List callees of $func.</dd> 
<dt>var_defs($var)</dt> 
<dd>Find locations where $var is defined.</dd> 
<dt>var_uses($var)</dt> 
<dd>Find locations where $var is used.</dd> 
<dt>var_assigns($var)</dt> 
<dd>Find locations where $var is assigned to.</dd> 
<dt>file_modules($file)</dt> 
<dd>List the modules defined in file $file.</dd> 
<dt>var_apropos($expr)</dt> 
<dd>Find variables matching $expr.</dd>
</dl> <h2>EXPORTS</h2>
<p>Nothing by default, but all sub and variable described above can be imported. &quot;Sepia::Xref&quot; also defines the tags &quot;:most&quot; for the above-listed functions, and &quot;:all&quot; for those and the variables as well.</p> <h2>BUGS</h2>
<dl> 
<dt>See B::Xref.</dt> 
 
<dt>module names are ignored when looking up a sub.</dt> 
 
<dt>file and line number guessing is evil</dt> 
<dd>Both should be done more cleanly and effectively. This is a hack because I don't quite understand what perl saves. We should be able to do as well as its warning messages.</dd> 
<dt>Some packages are not xref'd.</dt> 
<dd>Some &quot;internal&quot; packages are deliberately not cross-referenced, either because they are hairy and cause us problems, or because they are so commonly included as to be uninteresting. The current list includes all pragmatic modules, plus: B, O, AutoLoader, DynaLoader, XSLoader, Config, DB, VMS, FileHandle, Exporter, Carp, PerlIO::Layer.</dd> 
<dt>Tree-view is not fully functional</dt> 
<dd>Ideally, clicking the function names in tree view would take you to that function. This doesn't work. Also, more keys (like &quot;q&quot; to quit) should be implemented.</dd>
</dl> <h2>SEE ALSO</h2>
<p>&quot;B::Xref&quot;, of which &quot;Sepia::Xref&quot; is a bastard child.</p> <h2>AUTHOR</h2>
<p>B::Xref by Malcolm Beattie, m(angl|odifi)ed by Sean O'Rourke (seano@cpan.org).</p>
