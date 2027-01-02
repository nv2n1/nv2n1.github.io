---
title: "yambar-modules-i3(5)"
name: "yambar-modules-i3"
section: "5"
letter: "y"
url: "/docs/linux/man/5-yambar-modules-i3/"
description: "i3 – This module monitors i3 and sway workspaces"
---

<p>i3 – This module monitors i3 and sway workspaces</p> <h2>DESCRIPTION</h2>
<p>Unlike other modules where the <i>content</i> attribute is just a single <b>particle</b>, the i3 module's <i>content</i> is an associative array mapping i3/sway workspace names to a particle.</p>
<p>You can add an empty workspace name, <b>&quot;&quot;</b>, as a catch-all workspace particle. The <b>i3</b> module will fallback to this entry if it cannot find the workspace name in the <i>content</i> map.</p>
<p>It also recognizes the special name <b>current</b>, which always represents the currently focused workspace. On Sway, this can be used together with the <i>application</i> and <i>title</i> tags to replace the X11-only <b>xwindow</b> module.</p> <h2>TAGS</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Name</b></td> <td><b>Type</b></td> <td><b>Description</b></td> </tr> <tr> <td>name</td> <td>string</td> <td>The workspace name</td> </tr> <tr> <td>visible</td> <td>bool</td> <td>True if the workspace is currently visible (on any output)</td> </tr> <tr> <td>focused</td> <td>bool</td> <td>True if the workspace is currently focused</td> </tr> <tr> <td>urgent</td> <td>bool</td> <td>True if the workspace has the urgent flag set</td> </tr> <tr> <td>empty</td> <td>bool</td> <td>True if the workspace is empty (Sway only)</td> </tr> <tr> <td>state</td> <td>string</td> <td>One of <b>urgent</b>, <b>focused</b>, <b>unfocused</b> or <b>invisible</b> (note: <b>unfocused</b> is when it is visible, but neither focused nor urgent).</td> </tr> <tr> <td>application</td> <td>string</td> <td>Name of application currently focused on this workspace (Sway only - use the <b>xwindow</b> module in i3)</td> </tr> <tr> <td>title</td> <td>string</td> <td>This workspace's focused window's title</td> </tr> <tr> <td>mode</td> <td>string</td> <td>The name of the current mode</td> </tr>
</table>
 <h2>CONFIGURATION</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Name</b></td> <td><b>Type</b></td> <td><b>Req</b></td> <td><b>Description</b></td> </tr> <tr> <td>content</td> <td>associative array</td> <td>yes</td> <td>Unlike other modules, <i>content</i> is an associative array mapping workspace names to particles. Use <b>&quot;&quot;</b> to specify a default fallback particle, or <b>current</b> for the currently active workspace.</td> </tr> <tr> <td>sort</td> <td>enum</td> <td>no</td> <td>How to sort the list of workspaces; one of <i>none</i>, <i>native</i>, <i>ascending</i> or <i>descending</i>, defaults to <i>none</i>. Use <i>native</i> to sort numbered workspaces only.</td> </tr> <tr> <td>strip-workspace-numbers</td> <td>bool</td> <td>no</td> <td>If true, <b>N:</b> prefixes will be stripped from workspace names. Useful together with <b>sort</b>, to have the workspace order fixed.</td> </tr> <tr> <td>persistent</td> <td>list of strings</td> <td>no</td> <td>Persistent workspaces. I.e. workspaces that are never removed, even if empty.</td> </tr> <tr> <td>left-spacing</td> <td>int</td> <td>no</td> <td>Space, in pixels, on the left-side of each rendered workspace particle</td> </tr> <tr> <td>right-spacing</td> <td>int</td> <td>no</td> <td>Space, in pixels, on the right-side of each rendered workspace particle</td> </tr> <tr> <td>spacing</td> <td>int</td> <td>no</td> <td>Short-hand for setting both <i>left-spacing</i> and <i>right-spacing</i></td> </tr>
</table>
 <h2>EXAMPLES</h2>
<p>This renders all workspace names, with an <b>*</b> indicating the currently focused one. It also renders the currently focused application name and window title.</p>
 <pre>bar:
  left:
    - i3:
        content:
          &quot;&quot;:
            map:
              default: {string: {text: &quot;{name}&quot;}}
              conditions:
                state == focused: {string: {text: &quot;{name}*&quot;}}
          current: { string: {text: &quot;{application}: {title}&quot;}}</pre> <h2>SEE ALSO</h2>
<p><b>yambar-modules</b>(5), <b>yambar-particles</b>(5), <b>yambar-tags</b>(5), <b>yambar-decorations</b>(5)</p>
