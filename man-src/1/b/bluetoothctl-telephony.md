---
title: "bluetoothctl-telephony(1)"
name: "bluetoothctl-telephony"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bluetoothctl-telephony/"
description: "bluetoothctl-telephony – Telephony Submenu"
---

<p>bluetoothctl-telephony - Telephony Submenu</p> <h2>SYNOPSIS</h2>
<p>bluetoothctl [--options] [telephony.commands]</p><p>This submenu manages telephony features using the org.bluez.Telephony(5) and org.bluez.Call(5) interfaces.</p><h2>Telephony Commands</h2> <h3>list</h3>
<p>List available audio gateways.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; list</b></dd> 
<dt><b>Example Display all available HFP audio gateways</b></dt> 
<dd> <pre><b>&gt; list</b></pre>  </dd>
</dl><h3>show</h3>
<p>Show audio gateway information.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; show [telephony]</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.Telephony(5)</b> properties</dd> 
<dt><b>[telephony]</b></dt> 
<dd>Audio gateway device path (optional, shows current if omitted)</dd> 
<dt><b>Example Show information for currently selected audio gateway</b></dt> 
<dd> <pre><b>&gt; show</b></pre>  </dd> 
<dt><b>Example Show information for specific audio gateway device</b></dt> 
<dd> <pre><b>&gt; show /org/bluez/hci0/dev_00_11_22_33_44_55</b></pre>  </dd> 
<dt><b>Example Show information for another audio gateway</b></dt> 
<dd> <pre><b>&gt; show /org/bluez/hci0/dev_AA_BB_CC_DD_EE_FF</b></pre>  </dd>
</dl><h3>select</h3>
<p>Select default audio gateway.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; select &lt;telephony&gt;</b></dd> 
<dt><b>&lt;telephony&gt;</b></dt> 
<dd>Audio gateway device path to set as default</dd> 
<dt><b>Example Select specific audio gateway as default</b></dt> 
<dd> <pre><b>&gt; select /org/bluez/hci0/dev_00_11_22_33_44_55</b></pre>  </dd> 
<dt><b>Example Select different audio gateway as default</b></dt> 
<dd> <pre><b>&gt; select /org/bluez/hci0/dev_AA_BB_CC_DD_EE_FF</b></pre>  </dd>
</dl><h3>dial</h3>
<p>Dial number.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; dial &lt;number&gt; [telephony]</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.Telephony(5)</b> method <b>Dial</b></dd> 
<dt><b>&lt;number&gt;</b></dt> 
<dd>Phone number to dial</dd> 
<dt><b>[telephony]</b></dt> 
<dd>Audio gateway device path (optional, uses current if omitted)</dd> 
<dt><b>Example Dial number using currently selected audio gateway</b></dt> 
<dd> <pre><b>&gt; dial 555-1234</b></pre>  </dd> 
<dt><b>Example Dial international number using current audio gateway</b></dt> 
<dd> <pre><b>&gt; dial +1-555-123-4567</b></pre>  </dd> 
<dt><b>Example Dial emergency number using current audio gateway</b></dt> 
<dd> <pre><b>&gt; dial 911</b></pre>  </dd> 
<dt><b>Example Dial number using specific audio gateway</b></dt> 
<dd> <pre><b>&gt; dial 555-1234 /org/bluez/hci0/dev_00_11_22_33_44_55</b></pre>  </dd> 
<dt><b>Example Dial UK number using specific audio gateway</b></dt> 
<dd> <pre><b>&gt; dial +44-20-7946-0958 /org/bluez/hci0/dev_AA_BB_CC_DD_EE_FF</b></pre>  </dd> 
<dt><b>Example Dial with caller ID blocking</b></dt> 
<dd> <pre><b>&gt; dial *67-555-1234</b></pre>  </dd> 
<dt><b>Example Dial with caller ID hiding (GSM format)</b></dt> 
<dd> <pre><b>&gt; dial #31#555-1234</b></pre>  </dd>
</dl><h3>hangup-all</h3>
<p>Hangup all calls.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; hangup-all [telephony]</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.Telephony(5)</b> method <b>HangupAll</b></dd> 
<dt><b>[telephony]</b></dt> 
<dd>Audio gateway device path (optional, uses current if omitted)</dd> 
<dt><b>Example Terminate all active and waiting calls on current gateway</b></dt> 
<dd> <pre><b>&gt; hangup-all</b></pre>  </dd> 
<dt><b>Example Terminate all calls on specific audio gateway</b></dt> 
<dd> <pre><b>&gt; hangup-all /org/bluez/hci0/dev_00_11_22_33_44_55</b></pre>  </dd>
</dl><h3>list-calls</h3>
<p>List available calls.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; list-calls</b></dd> 
<dt><b>Example Display all active, waiting, and held calls</b></dt> 
<dd> <pre><b>&gt; list-calls</b></pre>  </dd>
</dl><h3>show-call</h3>
<p>Show call information.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; show-call &lt;call&gt;</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.Call(5)</b> properties</dd> 
<dt><b>&lt;call&gt;</b></dt> 
<dd>Call object path to display information for</dd> 
<dt><b>Example Show information for specific call</b></dt> 
<dd> <pre><b>&gt; show-call /org/bluez/hci0/dev_00_11_22_33_44_55/call1</b></pre>  </dd> 
<dt><b>Example Show information for another call</b></dt> 
<dd> <pre><b>&gt; show-call /org/bluez/hci0/dev_00_11_22_33_44_55/call2</b></pre>  </dd> 
<dt><b>Example Show call information from different device</b></dt> 
<dd> <pre><b>&gt; show-call /org/bluez/hci0/dev_AA_BB_CC_DD_EE_FF/call1</b></pre>  </dd>
</dl><h3>answer</h3>
<p>Answer call.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; answer &lt;call&gt;</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.Call(5)</b> method <b>Answer</b></dd> 
<dt><b>&lt;call&gt;</b></dt> 
<dd>Call object path to answer</dd> 
<dt><b>Example Answer incoming call</b></dt> 
<dd> <pre><b>&gt; answer /org/bluez/hci0/dev_00_11_22_33_44_55/call1</b></pre>  </dd> 
<dt><b>Example Answer waiting call</b></dt> 
<dd> <pre><b>&gt; answer /org/bluez/hci0/dev_00_11_22_33_44_55/call2</b></pre>  </dd> 
<dt><b>Example Answer call from different device</b></dt> 
<dd> <pre><b>&gt; answer /org/bluez/hci0/dev_AA_BB_CC_DD_EE_FF/call1</b></pre>  </dd>
</dl><h3>hangup</h3>
<p>Hangup call.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; hangup &lt;call&gt;</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.Call(5)</b> method <b>Hangup</b></dd> 
<dt><b>&lt;call&gt;</b></dt> 
<dd>Call object path to terminate</dd> 
<dt><b>Example Terminate specific active call</b></dt> 
<dd> <pre><b>&gt; hangup /org/bluez/hci0/dev_00_11_22_33_44_55/call1</b></pre>  </dd> 
<dt><b>Example Terminate waiting or held call</b></dt> 
<dd> <pre><b>&gt; hangup /org/bluez/hci0/dev_00_11_22_33_44_55/call2</b></pre>  </dd> 
<dt><b>Example Terminate call from different device</b></dt> 
<dd> <pre><b>&gt; hangup /org/bluez/hci0/dev_AA_BB_CC_DD_EE_FF/call1</b></pre>  </dd>
</dl><h2>RESOURCES</h2>
<p>&lt;http://www.bluez.org&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;linux-bluetooth@vger.kernel.org&gt;</p> <h2>Copyright</h2>
<p>Free use of this software is granted under the terms of the GNU Lesser General Public Licenses (LGPL).</p>
