---
title: "atkbd(4)"
name: "atkbd"
section: "4"
letter: "a"
url: "/docs/linux/man/4-atkbd/"
description: "atkbd – the AT keyboard interface"
---

<p><code>atkbd</code> – the AT keyboard interface</p> <h2>SYNOPSIS</h2>
<p>options ATKBD_DFLT_KEYMAP makeoptions ATKBD_DFLT_KEYMAP=_keymap_name_ options KBD_DISABLE_KEYMAP_LOAD device atkbd</p><p>In /boot/device.hints: hint.atkbd.0.at="atkbdc" hint.atkbd.0.irq="1"</p><h2>DESCRIPTION</h2>
<p>The <code>atkbd</code> driver, together with the <code>atkbdc</code> driver, provides access to the AT 84 keyboard or the AT enhanced keyboard which is connected to the AT keyboard controller.</p>
<p>This driver is required for the console driver syscons(4) or vt(4).</p>
<p>There can be only one <code>atkbd</code> device defined in the kernel configuration file. This device also requires the <code>atkbdc</code> keyboard controller to be present. The <i>irq</i> number must always be 1; there is no provision of changing the number.</p> <h3>Function Keys</h3>
<p>The AT keyboard has a number of function keys. They are numbered as follows and can be associated with strings by the kbdcontrol(1) command. You can use a keyboard map file (see kbdmap(5)) to map them to arbitrary keys, particularly the functions in the range from 65 to 96 which are not used by default.</p>

<dl> 
<dt>Function Key number</dt> 
<dd>Function Key</dd> 
<dt>1, 2,...12</dt> 
<dd>F1, F2,... F12</dd> 
<dt>13, 14,...24</dt> 
<dd>Shift+F1, Shift+F2,... Shift+F12</dd> 
<dt>25, 26,...36</dt> 
<dd>Ctl+F1, Ctl+F2,... Ctl+F12</dd> 
<dt>37, 38,...48</dt> 
<dd>Shift+Ctl+F1, Shift+Ctl+F2,... Shift+Ctl+F12</dd> 
<dt>49</dt> 
<dd>Home and Numpad 7 (without NumLock)</dd> 
<dt>50</dt> 
<dd>Up Arrow and Numpad 8 (without NumLock)</dd> 
<dt>51</dt> 
<dd>Page Up and Numpad 9 (without NumLock)</dd> 
<dt>52</dt> 
<dd>Numpad -</dd> 
<dt>53</dt> 
<dd>Left Arrow and Numpad 4 (without NumLock)</dd> 
<dt>54</dt> 
<dd>Numpad 5 (without NumLock)</dd> 
<dt>55</dt> 
<dd>Right Arrow and Numpad 6 (without NumLock)</dd> 
<dt>56</dt> 
<dd>Numpad +</dd> 
<dt>57</dt> 
<dd>End and Numpad 1 (without NumLock)</dd> 
<dt>58</dt> 
<dd>Down Arrow and Numpad 2 (without NumLock)</dd> 
<dt>59</dt> 
<dd>Page Down and Numpad 3 (without NumLock)</dd> 
<dt>60</dt> 
<dd>Ins and Numpad 0 (without NumLock)</dd> 
<dt>61</dt> 
<dd>Del</dd> 
<dt>62</dt> 
<dd>Left GUI Key</dd> 
<dt>63</dt> 
<dd>Right GUI Key</dd> 
<dt>64</dt> 
<dd>Menu</dd> 
<dt>65, 66,...96</dt> 
<dd>free (not used by default)</dd>
</dl>
<p>See the man page for the kbdcontrol(1) command for how to assign a string to the function key.</p> <h2>DRIVER CONFIGURATION</h2> <h3>Kernel Configuration Options</h3>
<p>The following kernel configuration options control the <code>atkbd</code> driver.</p>
<dl> 
<dt><i>ATKBD_DFLT_KEYMAP</i></dt> 
<dd>This option sets the default, built-in keymap of the <code>atkbd</code> driver to the named keymap. See EXAMPLES below.</dd> 
<dt><i>KBD_DISABLE_KEYMAP_LOAD</i></dt> 
<dd>The keymap can be modified by the kbdcontrol(1) command. This option will disable this feature and prevent the user from changing key assignment.</dd>
</dl> <h3>Driver Flags</h3>
<p>The <code>atkbd</code> driver accepts the following driver flags. They can be set either in /boot/device.hints, or else from within the boot loader (see loader(8)).</p>
<dl> 
<dt>bit 0 (FAIL_IF_NO_KBD)</dt> 
<dd>By default the <code>atkbd</code> driver will install even if a keyboard is not actually connected to the system. This option prevents the driver from being installed in this situation.</dd> 
<dt>bit 1 (NO_RESET)</dt> 
<dd>When this option is given, the <code>atkbd</code> driver will not reset the keyboard when initializing it. It may be useful for laptop computers whose function keys have special functions and these functions are forgotten when the keyboard is reset.</dd> 
<dt>bit 2 (ALT_SCANCODESET)</dt> 
<dd>Certain keyboards, such as those on some ThinkPad models, behave like the old XT keyboard and require this option.</dd> 
<dt>bit 3 (NO_PROBE_TEST)</dt> 
<dd>When this option is given, the <code>atkbd</code> driver will not test the keyboard port during the probe routine. Some machines hang during boot when this test is performed.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The <code>atkbd</code> driver requires the keyboard controller <code>atkbdc</code>. Thus, the kernel configuration file should contain the following lines.</p>

<p><code>device atkbdc</code></p>
<p><code>device atkbd</code></p>
<p>The following example shows how to set the default, built-in keymap to jp.106.kbd.</p>

<p><code>device atkbdc</code></p>
<p><code>options ATKBD_DFLT_KEYMAP</code></p>
<p><code>makeoptions ATKBD_DFLT_KEYMAP=jp.106</code></p>
<p><code>device atkbd</code></p>
<p>In both cases, you also need to have following lines in /boot/device.hints.</p>

<p><code>hint.atkbdc.0.at=&quot;isa&quot;</code></p>
<p><code>hint.atkbdc.0.port=&quot;0x060&quot;</code></p>
<p><code>hint.atkbd.0.at=&quot;atkbdc&quot;</code></p>
<p><code>hint.atkbd.0.irq=&quot;1&quot;</code></p> <h2>SEE ALSO</h2>
<p>kbdcontrol(1), atkbdc(4), psm(4), syscons(4), vt(4), kbdmap(5), loader(8)</p> <h2>HISTORY</h2>
<p>The <code>atkbd</code> driver first appeared in FreeBSD 3.1.</p> <h2>AUTHORS</h2>
<p>The <code>atkbd</code> driver was written by Søren Schmidt &lt;<a href="mailto:sos@FreeBSD.org">sos@FreeBSD.org</a>&gt; and Kazutaka Yokota &lt;<a href="mailto:yokota@FreeBSD.org">yokota@FreeBSD.org</a>&gt;. This manual page was written by Kazutaka Yokota.</p>
