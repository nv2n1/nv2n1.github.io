---
title: "yambar-modules(5)"
name: "yambar-modules"
section: "5"
letter: "y"
url: "/docs/linux/man/5-yambar-modules/"
description: "yambar-modules – configuration file"
---

<p>yambar-modules – configuration file</p> <h2>DESCRIPTION</h2>
<p>Modules are what monitors your system and provides data for the status bar.</p>
<p>All modules expose their data through <b>tags</b>. Each tag has a <b>name</b>, <b>type</b> and <b>value</b>. The name and type is fixed, while the value typically changes over time. See <b>yambar-tags</b>(5).</p>
<p>The tags are rendered by <i>particles</i>. Each particle has its own way of representing tag values. The simplest one is the <i>string</i> particle, which renders a text representation of the tag value. See <b>yambar-particles</b>(5).</p>
<p>Note that all the examples showed below have been kept simple. Here are a couple of tips that will improve the looks:</p> <h3>Use list particles to change font and/or color</h3>
<p>The <i>string</i> particle, for example, cannot change font or colors in the middle of its string. To do this, you need to wrap multiple <i>string</i> particles in a <i>list</i> particle.</p>
<p>This can be useful if you want to use an icon font for a glyph since the default fallback fonts provided by fontconfig may not favor your icon font.</p>
<p>Also remember there is a short version for lists (see <b>yambar-particles</b>(5))</p>
<p>For example, to render <i>backlight</i> as &quot; 20%&quot;, you could use:</p>
 <pre>content:
  - string:
      font: Font Awesome 6 Free:style=solid:pixelsize=14
      text: 
  - string:
      font: Adobe Helvetica:pixelsize=12
      text: &quot;{percent}%&quot;</pre> <h3>Use map particles to handle 'state'</h3>
<p>Several modules have a <i>state</i> tag that can be used to render different particles depending on the module's state.</p>
<p>For example, you might want different things to be shown for a <i>network</i> interface that is <b>down</b> or <b>up</b>. You could further differentiate between an <b>up</b> interface that has or has not an IP address assigned to it.</p>
<p>Below is an example, where a wired connection is not renderer at all when disconnected.</p>
<p>When connected, it is rendered in the default text color if it is up and also has an IPv4 address. If it is up, but does not have an IPv4 address, it is rendered in a semi-transparent white color.</p>
<p>Finally, if it is down, or in any other unknown state, it is rendered in red.</p>
 <pre>content:
  map:
    conditions:
      ~carrier: {empty: {}}
      carrier:
        map:
          default: {string: {text: , font: *awesome, foreground: ffffff66}}
          conditions:
            state == up:
              map:
                default: {string: {text: , font: *awesome}}
                conditions:
                  ipv4 == &quot;&quot;: {string: {text: , font: *awesome, foreground: ffffff66}}</pre> <h3>Use yaml anchors</h3>
<p>You often end up using the same definitions in a lot of places. This is particular true for fonts. But it can also be true when mapping state.</p>
<p>In these cases, you can define an anchor point, either at top-level, or in a module's <i>anchors</i> attribute:</p>
 <pre>awesome: &amp;awesome Font Awesome 6 Free:style=solid:pixelsize=14
</pre> <p>Then reference it in your particle definitions:</p>
 <pre>content:
  string: {text: , font: *awesome}</pre> <h2>GENERIC CONFIGURATION</h2>
<p>Each module defines its own configuration format. However, the following attributes are supported by all modules:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b>Name</b></td> <td><b>Type</b></td> <td><b>Req</b></td> <td><b>Description</b></td> </tr> <tr> <td>content</td> <td>particle</td> <td>yes</td> <td>A particle describing how the module's information is to be rendered. See <b>yambar-particles</b>(5)</td> </tr> <tr> <td>anchors</td> <td>associative array</td> <td>no</td> <td>Free-to-use associative array, where you can put yaml anchor definitions</td> </tr> <tr> <td>font</td> <td>font</td> <td>no</td> <td>Font to use in the content particle. This is an inherited attribute.</td> </tr> <tr> <td>foreground</td> <td>color</td> <td>no</td> <td>Foreground (text) color of the content particle. This is an inherited attribute.</td> </tr>
</table>
 <h2>BUILT-IN MODULES</h2>
<p>Available modules have their own pages:</p>
<p><b>yambar-modules-alsa</b>(5)</p>
<p><b>yambar-modules-backlight</b>(5)</p>
<p><b>yambar-modules-battery</b>(5)</p>
<p><b>yambar-modules-clock</b>(5)</p>
<p><b>yambar-modules-cpu</b>(5)</p>
<p><b>yambar-modules-disk-io</b>(5)</p>
<p><b>yambar-modules-dwl</b>(5)</p>
<p><b>yambar-modules-foreign-toplevel</b>(5)</p>
<p><b>yambar-modules-i3</b>(5)</p>
<p><b>yambar-modules-label</b>(5)</p>
<p><b>yambar-modules-mem</b>(5)</p>
<p><b>yambar-modules-mpd</b>(5)</p>
<p><b>yambar-modules-network</b>(5)</p>
<p><b>yambar-modules-pipewire</b>(5)</p>
<p><b>yambar-modules-pulse</b>(5)</p>
<p><b>yambar-modules-removables</b>(5)</p>
<p><b>yambar-modules-river</b>(5)</p>
<p><b>yambar-modules-script</b>(5)</p>
<p><b>yambar-modules-sway-xkb</b>(5)</p>
<p><b>yambar-modules-sway</b>(5)</p>
<p><b>yambar-modules-xkb</b>(5)</p>
<p><b>yambar-modules-xwindow</b>(5)</p> <h2>SEE ALSO</h2>
<p><b>yambar-particles</b>(5), <b>yambar-tags</b>(5), <b>yambar-decorations</b>(5)</p>
