---
title: "IPC::Signal(3)"
name: "ipc-signal"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ipc-signal/"
description: "IPC::Signal – Utility functions dealing with signals"
---

<p>IPC::Signal – Utility functions dealing with signals</p> <h2>SYNOPSIS</h2>
<pre><code>    $number = sig_num $name;
    $name   = sig_name $number;
    sig_translate_setup;
    $number = $Sig_num{$name};
    $name   = $Sig_name[$number];</code></pre><h2>DESCRIPTION</h2>
<p>This module contains utility functions for dealing with signals.</p>
<p>Nothing is exported by default.</p>
<dl> 
<dt><b>sig_num</b> <i>chopped-signal-name</i></dt> 
<dd>Returns the signal number of the signal whose name (sans &quot;SIG&quot;) is <i>chopped-signal-name</i>, or undef if there is no such signal. <p>This function is prototyped to take a single scalar argument.</p> </dd> 
<dt><b>sig_name</b> <i>signal-number</i></dt> 
<dd>Returns the chopped signal name (like &quot;HUP&quot;) of signal number <i>signal-number</i>, or undef if there is no such signal. <p>This function is prototyped to take a single scalar argument.</p> </dd> 
<dt><b>sig_translate_setup</b></dt> 
<dd>If you want to use the @Sig_name and %Sig_num variables directly you must call <b>sig_translate_setup</b> to initialize them. This isn't necessary if you only use the function interfaces <b>sig_name()</b> and <b>sig_num()</b>. <p>This function is prototyped to take no arguments.</p> </dd> 
<dt><b></b><b>%Sig_num</b><b></b></dt> 
<dd>A hash with chopped signal name keys (like &quot;HUP&quot;) and integer signal number values.</dd> 
<dt><b></b><b>@Sig_name</b><b></b></dt> 
<dd>An array mapping signal numbers to chopped signal names (like &quot;HUP&quot;).</dd>
</dl> <h2>AUTHOR</h2>
<p>Roderick Schertler &lt;<i>roderick@argon.org</i>&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1).</p>
