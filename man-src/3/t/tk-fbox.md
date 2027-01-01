---
title: "Tk::FBox(3)"
name: "tk-fbox"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-fbox/"
description: "Tk::FBox – a file dialog"
---

<p>Tk::FBox – a file dialog</p> <h2>SYNOPSIS</h2>
<pre><code>    use Tk::FBox;
    $file = $mw-&gt;FBox(...)-&gt;Show;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Tk::FBox&quot; is the dialog implementation behind the &quot;getOpenFile&quot;, &quot;getSaveFile&quot;, and &quot;chooseDirectory&quot; method calls in the Unix/X11 world. As such, it supports all options for these methods and additionally:</p>
<dl> 
<dt>-sortcmd =&gt; sub { $_[0] cmp $_[1] }</dt> 
<dd>Specified a callback for changing the sorting of the icons in the &quot;IconList&quot; widget. By default, perl's &quot;cmp&quot; operator will be used. <p>From the source code:</p>  <pre>  # Using -sortcmd is really strange :-(
  # $top-&gt;getOpenFile(-sortcmd =&gt; sub { package Tk::FBox; uc $b cmp uc $a});
  # or, un-perlish, but useable (now activated in code):
  # $top-&gt;getOpenFile(-sortcmd =&gt; sub { uc $_[1] cmp uc $_[0]});
    </pre> <p>This is an experimental option!</p> </dd> 
<dt>-type =&gt; $type</dt> 
<dd>Type should be &quot;open&quot; for choosing existing files to open (default), &quot;save&quot; for choosing existing or non-existing files to save, or &quot;dir&quot; for choosing directories.</dd> 
<dt>-filter =&gt; $glob</dt> 
<dd>A file glob to restrict displayed files. This is only active if no <b>-filetypes</b> are defined.</dd> 
<dt>-force =&gt; $bool</dt> 
<dd>If true, then there will be no dialog if a file already exists.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>The original tkfbox.tcl from Tcl/Tk is:</p>
<p>Copyright (c) 1994-1996 Sun Microsystems, Inc.</p>
<p>See the file &quot;license.terms&quot; for information on usage and redistribution of this file, and for a DISCLAIMER OF ALL WARRANTIES.</p>
<p>Translated to Perl/Tk by Slaven Rezic &lt;srezic@cpan.org&gt;.</p> <h2>SEE ALSO</h2>
<p>Tk::getOpenFile, Tk::IconList.</p>
