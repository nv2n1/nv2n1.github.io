---
title: "yambar-modules-script(5)"
name: "yambar-modules-script"
section: "5"
letter: "y"
url: "/docs/linux/man/5-yambar-modules-script/"
description: "script – This module executes a user-provided script (or binary!)"
---

<p>script – This module executes a user-provided script (or binary!)</p> <h2>DESCRIPTION</h2>
<p>This module executes a user-provided script (or binary!) that writes tags on its stdout.</p>
<p>Scripts can be run in two modes: yambar polled, or continuously. In the yambar polled mode, the script is expected to write one set of tags and then exit. Yambar will execute the script again after a configurable amount of time.</p>
<p>In continuous mode, the script is executed once. It will typically run in a loop, sending an updated tag set whenever it needs, or wants to. The last tag set is used (displayed) by yambar until a new tag set is received. This mode is intended to be used by scripts that depends on non-polling methods to update their state.</p>
<p>Tag sets, or <i>transactions</i>, are separated by an empty line (e.g. <b>echo &quot;&quot;</b>). The empty line is required to commit (update) the tag even for only one transaction.</p>
<p>Each <i>tag</i> is a single line on the format:</p>
 <pre>name|type|value</pre> <p>Where <i>name</i> is what you also use to refer to the tag in the yambar configuration, <i>type</i> is one of the tag types defined in <b>yambar-tags</b>(5), and <i>value</i> is the tag’s value.</p>
<p>Example:</p>
 <pre>var1|string|hello
var2|int|13
  &lt;empty&gt;
var1|string|world
var2|int|37
  &lt;empty&gt;</pre> <p>The example above consists of two transactions. Each transaction has two tags: one string tag and one integer tag. The second transaction replaces the tags from the first transaction. Note that <b></b>both<b></b> transactions need to be terminated with an empty line.</p>
<p>Supported <i>types</i> are:</p>

<ul> <li>string</li> <li>int</li> <li>bool</li> <li>float</li> <li>range:n-m (e.g. <b>var|range:0-100|57</b>)</li>
</ul> <h2>TAGS</h2>
<p>User defined.</p> <h2>CONFIGURATION</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Name</b></td> <td><b>Type</b></td> <td><b>Req</b></td> <td><b>Description</b></td> </tr> <tr> <td>path</td> <td>string</td> <td>yes</td> <td>Path to script/binary to execute. Must either be an absolute path, or start with <b>~/</b>.</td> </tr> <tr> <td>args</td> <td>list of strings</td> <td>no</td> <td>Arguments to pass to the script/binary.</td> </tr> <tr> <td>poll-interval</td> <td>integer</td> <td>no</td> <td>Number of milliseconds between each script run. If unset, or set to 0, continuous mode is used.</td> </tr>
</table>
 <h2>EXAMPLES</h2>
<p>Here is an &quot;hello world&quot; example script:</p>
 <pre>#!/bin/sh
while true; do
    echo &quot;test|string|hello&quot;
    echo &quot;&quot;
    sleep 3
    echo &quot;test|string|world&quot;
    echo &quot;&quot;
    sleep 3
done</pre> <p>This script runs in continuous mode, and will emit a single string tag, <i>test</i>, and alternate its value between <b>hello</b> and <b>world</b> every three seconds.</p>
<p>A corresponding yambar configuration could look like this:</p>
 <pre>bar:
  left:
    - script:
        path: /path/to/script.sh
        args: []
        content: {string: {text: &quot;{test}&quot;}}</pre> <p>Another example use case of this module could be to display currently playing song or other media from players that support MPRIS (Media Player Remote Interfacing Specification):</p>
 <pre>bar:
  center:
    - script:
        path: /usr/bin/playerctl
        args:
          - &quot;--follow&quot;
          - &quot;metadata&quot;
          - &quot;-f&quot;
          - |
            status|string|{{status}}
            artist|string|{{artist}}
            title|string|{{title}}
        content:
          map:
            conditions:
              status == Paused: {empty: {}}
              status == Playing:
                content: {string: {text: &quot;{artist} - {title}&quot;}}</pre> <p>The above snippet runs a <i>playerctl</i> utility in <i>--follow</i> mode, reacting to media updates on DBUS and outputting status, artist and title of media being played in a format that is recognized by yambar. See <i>playerctl</i> documentation for more available metadata fields and control over which players get used.</p> <h2>SEE ALSO</h2>
<p><b>yambar-modules</b>(5), <b>yambar-particles</b>(5), <b>yambar-tags</b>(5), <b>yambar-decorations</b>(5)</p>
