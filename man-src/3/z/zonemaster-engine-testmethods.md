---
title: "Zonemaster::Engine::TestMethods(3)"
name: "zonemaster-engine-testmethods"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zonemaster-engine-testmethods/"
description: "Zonemaster::Engine::TestMethods – Methods common to Test Specification used in test modules"
---

<p>Zonemaster::Engine::TestMethods – Methods common to Test Specification used in test modules</p> <h2>SYNOPSIS</h2>
<pre><code>    my @results = Zonemaster::Engine::TestMethods-&gt;method1($zone);</code></pre><h2>METHODS</h2>
<p>For details on what these methods implement, see the test specification documents.</p>
<dl> 
<dt>method1($zone)</dt> 
<dd>Returns either a Zonemaster::Engine::Zone or undef.</dd> 
<dt>method2($zone)</dt> 
<dd>Returns an arrayref of Zonemaster::Engine::DNSName objects.</dd> 
<dt>method3($zone)</dt> 
<dd>Returns an arrayref of Zonemaster::Engine::DNSName objects.</dd> 
<dt>method4($zone)</dt> 
<dd>Returns something that behaves like an arrayref of Zonemaster::Engine::Nameserver objects.</dd> 
<dt>method5($zone)</dt> 
<dd>Returns something that behaves like an arrayref of Zonemaster::Engine::Nameserver objects.</dd> 
<dt>method2and3($zone)</dt> 
<dd>Returns the union of Zonemaster::Engine::DNSName objects returned by method2($zone) and method3($zone) in a arrayref. The elements are sorted according to their string representation.</dd> 
<dt>method4and5($zone)</dt> 
<dd>Returns the union of Zonemaster::Engine::Nameserver objects returned by method4($zone) and method5($zone) in a arrayref. The elements are sorted according to their string representation.</dd>
</dl>
