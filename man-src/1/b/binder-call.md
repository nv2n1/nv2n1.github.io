---
title: "binder-call(1)"
name: "binder-call"
section: "1"
letter: "b"
url: "/docs/linux/man/1-binder-call/"
description: "binder-call – perform binder transactions from the command line"
---

<p>binder-call – perform binder transactions from the command line</p> <h2>SYNOPSIS</h2>
<pre><code>binder-call [OPTION...] NAME CODE [VALUE1 [VALUE2 ...]] [reply [TYPE1 [TYPE2 ...]]]</code></pre><h2>DESCRIPTION</h2>
<p><b>binder-call</b> sends a transaction to the binder service <i>NAME</i> (registered with <b>servicemanager</b>). The transaction code <i>CODE</i> must be (&gt;= 1).</p>
<p>Optional <i>VALUE</i> arguments constitute the transaction data parcel. Values can be integers, floats, strings, structs, or vectors formatted according to the type descriptions below. By default, types are interpreted as HIDL; the <b>--aidl</b> switch enables AIDL semantics.</p>
<p>If the transaction expects a reply, the keyword <b>reply</b> is followed by a list of type specifiers that describe the reply parcel layout. The reply is printed in a human‑readable form.</p>
<p>The binder device can be selected with <b>--device</b>. A one‑way transaction (no reply) is used if <b>--oneway</b> is given.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b>, <b>--device</b>=<i>DEVICE</i></dt> 
<dd>Binder device to use (default: <i>/dev/binder</i>).</dd> 
<dt><b>-o</b>, <b>--oneway</b></dt> 
<dd>Use a one‑way transaction (no reply expected).</dd> 
<dt><b>-a</b>, <b>--aidl</b></dt> 
<dd>Treat argument and reply types as AIDL instead of HIDL.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Enable verbose output.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Suppress non‑error messages.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help options.</dd>
</dl> <h2>ARGUMENT FORMAT</h2>
<p>Values before <b>reply</b> may be written as:</p>

<p><b>[0-9]*:8</b>	8‑bit integer
<br/>
<b>[0-9]*</b>	32‑bit integer
<br/>
<b>[0-9]*L</b>	64‑bit integer
<br/>
<b>[0-9]*.[0-9]*</b>	32‑bit float
<br/>
<b>[0-9]*.[0-9]*L</b>	64‑bit double
<br/>
<b>&quot;[^&quot;]*&quot;</b>	8‑bit AIDL string
<br/>
<b>&quot;[^&quot;]*&quot;u</b>	UTF‑16 AIDL string
<br/>
<b>&quot;[^&quot;]*&quot;h</b>	8‑bit HIDL string
<br/>
<b>{ V1 V2 ... VN }</b>	struct containing the given values
<br/>
<b>[ V1 V2 ... VN ]</b>	vector of length N (all values must share the same type)</p>
<p>Reply type specifiers after <b>reply</b> are:</p>

<p><b>i8</b>	8‑bit integer
<br/>
<b>i32</b>	32‑bit integer
<br/>
<b>i64</b>	64‑bit integer
<br/>
<b>s8</b>	8‑bit AIDL string
<br/>
<b>s16</b>	UTF‑16 AIDL string
<br/>
<b>hstr</b>	8‑bit HIDL string
<br/>
<b>f</b> or <b>float</b>	32‑bit float
<br/>
<b>d</b> or <b>double</b>	64‑bit double
<br/>
<b>[ TYPE ]</b>	vector of <i>TYPE</i>
<br/>
<b>{ TYPE1 TYPE2 ... }</b>	struct with the given member types</p> <h2>EXAMPLE</h2>
<p>Call the <b>getSensorsList</b> method (transaction code 1) on the HIDL sensors service and decode the returned vector of sensor structs:</p>

<pre>binder-call -d /dev/hwbinder \
  android.hardware.sensors@1.0::ISensors/default 1 \
  reply i32 &quot;[ { i32 i32 hstr hstr i32 i32 hstr f f f i32 i32 i32 hstr i32 i32 } ]&quot;
</pre> <h2>SEE ALSO</h2>
<p><b>binder-list</b>(1), <b>binder-ping</b>(1), <b>binder-bridge</b>(1)</p>
<p>Project repository: <i>https://github.com/mer-hybris/libgbinder</i></p>
