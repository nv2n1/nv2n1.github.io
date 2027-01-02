---
title: "yambar-modules-dwl(5)"
name: "yambar-modules-dwl"
section: "5"
letter: "y"
url: "/docs/linux/man/5-yambar-modules-dwl/"
description: "dwl – This module provides information about dwl tags, and information."
---

<p>dwl – This module provides information about dwl tags, and information.</p> <h2>DESCRIPTION</h2>
<p>This module provides a map of each tags present in dwl.</p>
<p>Each tags has its <i>id</i>, its <i>name</i>, its status (<i>selected</i>, <i>empty</i>, <i>urgent</i>) and the global data like <i>title</i>, <i>appid</i>, <i>fullscreen</i>, <i>floating</i>, <i>selmon</i>, and <i>layout</i>). The tags start a 1. For needs where you only want information about the global data and not the <i>tags</i>, there is a tag with the id <i>0</i> that contains only the global data.</p>
<p>This module will track <b>only</b> the monitor where yambar was launched on. If you have a multi monitor setup, please launch yambar on each of your monitors.</p>
<p>Please, be aware that only <b>one instance</b> of this module is supported. Running multiple instances at the same time may result in <b>undefined behavior</b>.</p> <h2>TAGS</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Name</b></td> <td><b>Type</b></td> <td><b>Description</b></td> </tr> <tr> <td>id</td> <td>int</td> <td>dwl tag id.</td> </tr> <tr> <td>name</td> <td>string</td> <td>The name of the tag (defaults to <i>id</i> if not set).</td> </tr> <tr> <td>selected</td> <td>bool</td> <td>True if the tag is currently selected.</td> </tr> <tr> <td>empty</td> <td>bool</td> <td>True if there are no windows in the tag.</td> </tr> <tr> <td>urgent</td> <td>bool</td> <td>True if the tag has the urgent flag set.</td> </tr> <tr> <td>title</td> <td>string</td> <td>The currently focused window's title.</td> </tr> <tr> <td>appid</td> <td>string</td> <td>The currently focused window's application id.</td> </tr> <tr> <td>fullscreen</td> <td>bool</td> <td>True if there is a fullscreen window in the current tag.</td> </tr> <tr> <td>floating</td> <td>bool</td> <td>True if there is a floating window in the current tag.</td> </tr> <tr> <td>selmon</td> <td>bool</td> <td>True if the monitor is actually focused.</td> </tr> <tr> <td>layout</td> <td>string</td> <td>The actual layout name of the tag.</td> </tr>
</table>
 <h2>CONFIGURATION</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Name</b></td> <td><b>Type</b></td> <td><b>Req</b></td> <td><b>Description</b></td> </tr> <tr> <td>number-of-tags</td> <td>int</td> <td>yes</td> <td>The number of defined tags in the dwl `config.def.h`.</td> </tr> <tr> <td>name-of-tags</td> <td>list</td> <td>false</td> <td>The name of the tags (must have the same length that <i>number-of-tags</i>).</td> </tr> <tr> <td>dwl-info-filename</td> <td>string</td> <td>yes</td> <td>The filepath to the log emitted by dwl when running.</td> </tr>
</table>
 <h2>EXAMPLES</h2> <pre>bar:
  left:
    - dwl:
        number-of-tags: 9
        dwl-info-filename: &quot;/home/ogromny/dwl_info&quot;
        name-of-tags: [ , , , , , , , ,  ]
        content:
          list:
            items:
              - map:
                  conditions:
                    # default tag
                    id == 0: {string: {text: &quot;{layout} {title}&quot;}}
                    selected: {string: {text: &quot;-&gt; {name}&quot;}}
                    ~empty: {string: {text: &quot;{name}&quot;}}
                    urgent: {string: {text: &quot;=&gt; {name} &lt;=&quot;}}</pre> <h2>SEE ALSO</h2>
<p><b>yambar-modules</b>(5), <b>yambar-particles</b>(5), <b>yambar-tags</b>(5), <b>yambar-decorations</b>(5)</p>
