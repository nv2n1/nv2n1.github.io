---
title: "sopwith.cfg(5)"
name: "sopwith-cfg"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sopwith-cfg/"
description: "sopwith.cfg – configuration file for SDL Sopwith"
---

<p>sopwith.cfg – configuration file for SDL Sopwith</p> <h2>DESCRIPTION</h2>
<p><i>sopwith.cfg</i> is the configuration file for <b>sopwith</b>(6). The settings stored in <i>sopwith.cfg</i> are usually modified in-game via the options menu.</p>
<p><i>sopwith.cfg</i> is normally stored in the user's home directory, as <i>~/.local/share/SDL Sopwith/default.cfg</i>. The path can be overridden using the <b>XDG_DATA_HOME</b> environment variable (see the XDG Base Directory Specification). <br/>
</p> <h2>FILE FORMAT</h2>
<p>The file is a plain-text file, consisting of a list of configuration options and their values, separated by whitespace. Each option is stored on a separate line.</p>
<p>For example:</p> <p>integer_value 1 <br/> integer_value2 1</p> <p>Lines beginning with &quot;#&quot; are interpreted as comments and will be ignored. Invalid lines or comments in the file will generate a warning, but will otherwise be ignored.</p>
<p>Some options are used for keyboard key bindings; these are stored as integer values containing the keyboard scan code of the key to be bound to. Boolean values are also stored as integers, with a value of zero usually indicating &quot;false&quot; and a non-zero value indicating &quot;true&quot;.</p>
 <h2>CONFIGURATION VARIABLES</h2>
<dl> 
<dt><b>vid_fullscreen</b></dt> 
<dd>If 1, the game runs full screen rather than in a window. By default this is 0.</dd> 
<dt><b>conf_solidground</b></dt> 
<dd>If 1, display the ground as a solid white block, reproducing the visual appearance of &quot;Sopwith 1&quot;. If 0, the ground is displayed as a line, reproducing the visual appearance of &quot;Sopwith 2&quot;. By default this is 0.</dd> 
<dt><b>conf_video_palette</b></dt> 
<dd>Video palette to use for display. Valid values are 0 (CGA 1), 1 (CGA 2), 2 (CGA 3), 3 (Mono Amber), 4 (Mono Green), 5 (Mono Grey), 6 (Tosh LCD 1), 7 (Tosh LCD 2), 8 (Tosh LCD 3), 9 (IBM LCD), 10 (Tandy LCD), 11 (Gas Plasma) or 12 (Atari).</dd> 
<dt><b>conf_hudsplats</b></dt> 
<dd>If 1, &quot;splats&quot; are shown on the screen when the plane takes damage: splatted birds are shown on the screen after a bird strike; windscreen &quot;cracks&quot; are shown if the plane is hit by bullets, and the whole screen turns magenta after flying through an ox. This feature was added by the original author of Sopwith in the &quot;Network Edition&quot; release. By default this is 0.</dd> 
<dt><b>conf_wounded</b></dt> 
<dd>If 1, planes can take a single unit of damage without crashing. Your plane becomes slower to turn when wounded. This feature was added by the original author of Sopwith in the &quot;Network Edition&quot; release. By default this is 0.</dd> 
<dt><b>conf_animals</b></dt> 
<dd>If 1, oxen and birds appear in the game. These were added in &quot;Sopwith 2&quot; but were not present in the original &quot;Sopwith 1&quot;. By default this is 1.</dd> 
<dt><b>conf_harrykeys</b></dt> 
<dd>If 1, the <b>key_pullup</b> and <b>key_pulldown</b> controls turn your plane relative to the screen, rather than your plane. It is a common point of confusion that the direction of turning appears to &quot;reverse&quot; when the plane is flipped / flying towards the left. By default this is 0.</dd> 
<dt><b>conf_big_explosions</b></dt> 
<dd>If 1, oil tanks produce a huge explosion when destroyed. This reproduces the behavior found in both &quot;Sopwith 1&quot; and &quot;Sopwith 2&quot;, but the magnitude of the explosion was dialed back significantly in the &quot;Network Edition&quot; release. The default is 1.</dd> 
<dt><b>conf_medals</b></dt> 
<dd>If 1, medals are sometimes awarded to the player on return to base. Some details can be found in the &quot;MEDALS&quot; section of <b>sopwith</b>(6). The medals do not have any effect on gameplay. By default this is 1.</dd>
</dl> <h2>KEY BINDINGS</h2>
<p>The following settings determine the in-game controls. These are keyboard scancodes, so the key binding does not change with keyboard layout. However, the name for the key as shown in the in-game options menu should match the current keyboard layout. The values for these settings are scancodes from <a href="https://www.usb.org/sites/default/files/documents/hut1_12v2.pdf">the USB standard for HID devices.</a></p>
<dl> 
<dt><b>key_accelerate</b></dt> 
<dd>Key to accelerate the plane. Default is &quot;X&quot; on a US layout keyboard.</dd> 
<dt><b>key_decelerate</b></dt> 
<dd>Key to decelerate the plane. Decelerating too much may cause the plane to stall. Default is &quot;Z&quot; on a US layout keyboard.</dd> 
<dt><b>key_pullup</b></dt> 
<dd>Key to pull up (aim the plane towards the sky). Default is &quot;,&quot; on a US layout keyboard. Note that <b>conf_harrykeys</b> may change the behavior of this key binding.</dd> 
<dt><b>key_pulldown</b></dt> 
<dd>Key to pull down (aim the plane towards the ground. Default is &quot;/&quot; on a US layout keyboard. Note that <b>conf_harrykeys</b> may change the behavior of this key binding.</dd> 
<dt><b>key_flip</b></dt> 
<dd>Key to flip the plane upside down. Default is &quot;.&quot; on a US layout keyboard.</dd> 
<dt><b>key_fire</b></dt> 
<dd>Key to fire the machine gun. Default on a US layout keyboard is the spacebar.</dd> 
<dt><b>key_dropbomb</b></dt> 
<dd>Key to drop a bomb. Default is &quot;B&quot; on a US layout keyboard.</dd> 
<dt><b>key_home</b></dt> 
<dd>Key to autopilot the plane home to base. Default is &quot;H&quot; on a US layout keyboard.</dd>
</dl> <h2>HIDDEN SETTINGS</h2>
<p>The following are &quot;hidden settings&quot;: they cannot be edited in-game via the options menu, and editing the configuration file is the only way to change them.</p>
<dl> 
<dt><b>snd_tinnyfilter</b></dt> 
<dd>If 1, a filter is applied to the sound output so that it sounds more like a tinny PC speaker that's inside a metal PC case. By default this is 1.</dd> 
<dt><b>conf_missiles</b></dt> 
<dd>Enable missiles and starbursts (flares). This is a feature that was originally added by the author of Sopwith in the &quot;Network Edition&quot; release, but has been hidden as it significantly changes the gameplay in a way that doesn't fit the game's theme and also isn't particularly fun.</dd> 
<dt><b>key_missile</b></dt> 
<dd>Fire missile, if <b>conf_missiles</b> is enabled. Default key is &quot;V&quot; on a US layout keyboard.</dd> 
<dt><b>key_starburst</b></dt> 
<dd>Launch starburst (flare) if <b>conf_missiles</b> is enabled. Default key is &quot;C&quot; on a US layout keyboard.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>sopwith</b>(6)</p>
