---

title: "xkbvleds(1)"
name: "xkbvleds"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xkbvleds/"
description: "xkbvleds – XKB extension user utility"
---

<p>xkbvleds – XKB extension user utility</p> <h2>SYNOPSIS</h2>
<pre><code>xkbvleds [-indpy &lt;name&gt;] [-watch &lt;leds&gt;] [[-+]automatic] [[-+]explicit] [[-+]name] [[-+]real] [[-+]virtual] [-intersection] [-union]</code></pre><h2>DESCRIPTION</h2>
<p>This program is used to display the state of LEDs on an XKB keyboard. It reports the changes in the fundamental components of the XKB state which includes the effective compatibility state. The default set of LEDs is -union +name +automatic +real.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-indpy &lt;name&gt;</b></dt> 
<dd>Mask of LEDs to watch</dd> 
<dt><b>-watch &lt;leds&gt;</b></dt> 
<dd>turn on synchronization</dd> 
<dt><b>∓automatic</b></dt> 
<dd>(Don't) watch automatic LEDs</dd> 
<dt><b>∓explicit</b></dt> 
<dd>(Don't) watch explicit LEDs</dd> 
<dt><b>∓name</b></dt> 
<dd>(Don't) watch named LEDs</dd> 
<dt><b>∓real</b></dt> 
<dd>(Don't) watch real LEDs</dd> 
<dt><b>∓virtual</b></dt> 
<dd>(Don't) watch virtual LEDs</dd> 
<dt><b>-intersection</b></dt> 
<dd>Watch only LEDs in all desired sets</dd> 
<dt><b>-union</b></dt> 
<dd>Watch LEDs in any desired sets</dd> 
<dt><b>-help</b></dt> 
<dd>print list of options and exit</dd> 
<dt><b>-version</b></dt> 
<dd>print program version and exit</dd>
</dl>
