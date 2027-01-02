---
title: "gammastep-indicator(1)"
name: "gammastep-indicator"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gammastep-indicator/"
description: "gammastep – set color temperature of display according to time of day"
---

<p>gammastep – set color temperature of display according to time of day</p> <h2>SYNOPSIS</h2>
<pre><code>gammastep [-l LAT:LON | -l PROVIDER:OPTIONS] [-t DAY:NIGHT] [OPTIONS...]</code></pre><h2>DESCRIPTION</h2>
<p><b>gammastep</b> adjusts the color temperature of your screen according to your surroundings. This may help your eyes hurt less or reduce the risk for delayed sleep phase syndrome if you are working in front of the screen at night.</p>
<p>The color temperature is set according to the position of the sun. A different color temperature is set during night and daytime. During twilight and early morning, the color temperature transitions smoothly from night to daytime temperature to allow your eyes to slowly adapt over a period of about an hour. At night the color temperature should be set to match the lamps in your room. This is typically a low temperature at around 3000K-4000K (default is 4500K). During the day, the color temperature should match the light from outside, typically around 5500K-6500K (default is 6500K). The light has a higher temperature on an overcast day.</p>
<p>In addition to the command-line tool <b>gammastep</b>, the GUI <b>gammastep-indicator</b> provides an alternative interface that shows up as a notification icon in the desktop environment.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Display help message.</dd> 
<dt><b>-v</b></dt> 
<dd>Enable verbose output.</dd> 
<dt><b>-V</b></dt> 
<dd>Show program version.</dd> 
<dt><b>-b</b> <i>DAY</i><b>:</b><i>NIGHT</i></dt> 
<dd>Screen brightness to apply (between 0.1 and 1.0).</dd> 
<dt><b>-c</b> <i>FILE</i></dt> 
<dd>Load settings from specified configuration file.</dd> 
<dt><b>-g</b> <i>R</i><b>:</b><i>G</i><b>:</b><i>B</i></dt> 
<dd>Additional gamma correction to apply.</dd> 
<dt><b>-l</b> <i>LAT</i><b>:</b><i>LON</i></dt> 
<dd>Your current location, in degrees, given as floating point numbers, towards north and east, with negative numbers representing south and west, respectively.</dd> 
<dt><b>-l</b> <i>PROVIDER</i>[<b>:</b><i>OPTIONS</i>]</dt> 
<dd>Select provider for automatic location updates (Use <b>&quot;-l list&quot;</b> to see available providers).</dd> 
<dt><b>-m</b> <i>METHOD</i>[<b>:</b><i>OPTIONS</i>]</dt> 
<dd>Method to use to set color temperature (Use <b>&quot;-m list&quot;</b> to see available methods).</dd> 
<dt><b>-o</b></dt> 
<dd>One-shot mode (do not continuously adjust color temperature). Use this with the <b>-P</b> option to clear the existing gamma ramps before applying the new color temperature.</dd> 
<dt><b>-O</b> <i>TEMP</i></dt> 
<dd>One-shot manual mode (set color temperature). Use this with the <b>-P</b> option to clear the existing gamma ramps before applying the new color temperature.</dd> 
<dt><b>-p</b></dt> 
<dd>Print mode (only print parameters and exit).</dd> 
<dt><b>-P</b></dt> 
<dd>Reset existing gamma ramps before applying new color effect.</dd> 
<dt><b>-x</b></dt> 
<dd>Reset mode (remove adjustment from screen).</dd> 
<dt><b>-r</b></dt> 
<dd>Disable fading between color temperatures.</dd> 
<dt><b>-t</b> <i>DAY</i><b>:</b><i>NIGHT</i></dt> 
<dd>Color temperature to set at daytime/night.</dd>
</dl>
<p>The neutral temperature is 6500K. Using this value will not change the color temperature of the display. Setting the color temperature to a value higher than this results in more blue light, and setting a lower value will result in more red light.</p>
<p>Default temperature values:</p>
<dl> 
 
<dd>Daytime: 6500K, night: 4500K</dd>
</dl> <h2>CONFIGURATION FILE</h2>
<p>A configuration file with the name <i>config.ini</i> can optionally be placed in <i>~/.config/gammastep/</i> (if the environment variable XDG_CONFIG_HOME is undefined) or <i>${XDG_CONFIG_HOME}/gammastep/</i> (if XDG_CONFIG_HOME is defined). The file has standard INI format. General program options are placed under the <b>general</b> header, while options for location providers and adjustment methods are placed under a header with the name of that provider or method. General options are:</p>
<dl> 
<dt><b>temp-day</b> = <i>integer</i></dt> 
<dd>Daytime temperature</dd> 
<dt><b>temp-night</b> = <i>integer</i></dt> 
<dd>Night temperature</dd> 
<dt><b>fade</b> = <i>0 or 1</i></dt> 
<dd>Disable or enable fading between color temperatures.</dd> 
<dt><b>brightness-day</b> = <i>0.1-1.0</i></dt> 
<dd>Screen brightness at daytime</dd> 
<dt><b>brightness-night</b> = <i>0.1-1.0</i></dt> 
<dd>Screen brightness at night</dd> 
<dt><b>elevation-high</b> = <i>decimal</i></dt> 
<dd>The solar elevation in degrees for the transition to daytime</dd> 
<dt><b>elevation-low</b> = <i>decimal</i></dt> 
<dd>The solar elevation in degrees for the transition to night</dd> 
<dt><b>dawn-time</b> = <i>HH</i><b>:</b><i>MM</i>[<b>-</b><i>HH</i><b>:</b><i>MM</i>]</dt> 
<dd>The custom time interval for the transition from night to day in the morning. When specified, the solar elevation will not be used to determine the current daytime/night period. If this option is set, dusk-time must also be specified.</dd> 
<dt><b>dusk-time</b> = <i>HH</i><b>:</b><i>MM</i>[<b>-</b><i>HH</i><b>:</b><i>MM</i>]</dt> 
<dd>The custom time interval for the transition from day to night in the evening. When specified, the solar elevation will not be used to determine the current daytime/night period. If this option is set, dawn-time must also be specified.</dd> 
<dt><b>gamma</b> = <i>R</i><b>:</b><i>G</i><b>:</b><i>B</i></dt> 
<dd>Gamma adjustment to apply (day and night)</dd> 
<dt><b>gamma-day</b> = <i>R</i><b>:</b><i>G</i><b>:</b><i>B</i></dt> 
<dd>Gamma adjustment to apply at daytime</dd> 
<dt><b>gamma-night</b> = <i>R</i><b>:</b><i>G</i><b>:</b><i>B</i></dt> 
<dd>Gamma adjustment to apply at night</dd> 
<dt><b>adjustment-method</b> = <i>name</i></dt> 
<dd>Select adjustment method. Options for the adjustment method can be given under the configuration file heading of the same name.</dd> 
<dt><b>location-provider</b> = <i>name</i></dt> 
<dd>Select location provider. Options for the location provider can be given under the configuration file heading of the same name.</dd>
</dl>
<p>Options for location providers and adjustment methods can be found in the help output of the providers and methods.</p> <h2>EXAMPLE</h2>
<p>Example for Copenhagen, Denmark:</p>
<dl> 
 
<dd><b>$</b> gammastep -l 55.7:12.6 -t 5700:3600 -g 0.8 -m randr -v</dd>
</dl>
<p>An example configuration file with the same effect as the above command line:</p>
<dl> 
 
<dd> <pre>[<b>general</b>]
temp-day=5700
temp-night=3600
gamma=0.8
adjustment-method=randr
location-provider=manual
[<b>manual</b>]
lat=55.7
lon=12.6</pre> </dd>
</dl> <h2>HOOKS</h2>
<p>Executables (e.g. scripts) placed in folder <i>~/.config/gammastep/hooks</i> will be run when a certain event happens. The first parameter to the script indicates the event and further parameters may indicate more details about the event. The event <b>period-changed</b> is indicated when the period changes (<b>night</b>, <b>daytime</b>, <b>transition</b>). The second parameter is the old period and the third is the new period. The event is also signaled at startup with the old period set to <b>none</b>. Any dotfiles in the folder are skipped.</p>
<p>A simple script to handle these events can be written like this:</p>
<dl> 
 
<dd> <pre>#!/bin/sh
case <b>$1</b> in
    <b>period-changed</b>)
        exec notify-send &quot;Gammastep&quot; &quot;Period changed to <b>$3</b>&quot;
esac</pre> </dd>
</dl> <h2>AUTHOR</h2>
<p><b>gammastep</b> was written by Jon Lund Steffensen &lt;jonlst@gmail.com&gt;, and is now maintained by Cameron Nemo &lt;cam@nohom.org&gt;.</p>
<p>Both <b>gammastep</b> and this manual page are released under the GNU General Public License, version 3.</p> <h2>BUGS</h2>
<p>Please report bugs to &lt;https://gitlab.freedesktop.org/CameronNemo/gammastep/issues&gt;</p> <h2>KNOWN ISSUES</h2>
<p><b>gammastep</b> will not affect the color of your cursor when your graphics driver is configured to use hardware cursors. Some graphics drivers have an option to disable hardware cursors.</p>
