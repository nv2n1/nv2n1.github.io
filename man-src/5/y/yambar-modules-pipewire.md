---
title: "yambar-modules-pipewire(5)"
name: "yambar-modules-pipewire"
section: "5"
letter: "y"
url: "/docs/linux/man/5-yambar-modules-pipewire/"
description: "pipewire – Monitors pipewire for volume, mute/unmute, device change"
---

<p>pipewire – Monitors pipewire for volume, mute/unmute, device change</p> <h2>TAGS</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Name</b></td> <td><b>Type</b></td> <td><b>Description</b></td> </tr> <tr> <td>type</td> <td>string</td> <td>Either &quot;source&quot; (capture) or &quot;sink&quot; (speaker)</td> </tr> <tr> <td>name</td> <td>string</td> <td>Current device name</td> </tr> <tr> <td>description</td> <td>string</td> <td>Current device description</td> </tr> <tr> <td>form_factor</td> <td>string</td> <td>Current device form factor (headset, speaker, mic, etc)</td> </tr> <tr> <td>bus</td> <td>string</td> <td>Current device bus (bluetooth, alsa, etc)</td> </tr> <tr> <td>icon</td> <td>string</td> <td>Current device icon name</td> </tr> <tr> <td>muted</td> <td>bool</td> <td>True if muted, otherwise false</td> </tr> <tr> <td>linear_volume</td> <td>range</td> <td>Linear volume in percentage (with 0 as min and 100 as max)</td> </tr> <tr> <td>cubic_volume</td> <td>range</td> <td>Cubic volume (used by pulseaudio) in percentage (with 0 as min and 100 as max)</td> </tr>
</table>
 <h2>CONFIGURATION</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Name</b></td> <td><b>Type</b></td> <td><b>Req</b></td> <td><b>Description</b></td> </tr> <tr> <td>content</td> <td>particle</td> <td>yes</td> <td>Unlike other modules, <i>content</i> is a template particle that will be expanded twice (i.e. into a list of two elements). The first element is the 'sink', and the second element the 'source'.</td> </tr>
</table>
 <h2>EXAMPLES</h2> <pre>bar:
  left:
    - pipewire:
        anchors:
          volume: &amp;volume
            conditions:
              muted: {string: {text: &quot;{linear_volume}%&quot;, foreground: ff0000ff}}
              ~muted: {string: {text: &quot;{linear_volume}%&quot;}}
        content:
          list:
            items:
              - map:
                  conditions:
                    type == &quot;sink&quot;:
                      map:
                        conditions:
                          icon == &quot;audio-headset-bluetooth&quot;:
                            string: {text: &quot;🎧  &quot;}
                        default:
                          - ramp:
                              tag: linear_volume
                              items:
                                - string: {text: &quot;🔈  &quot;}
                                - string: {text: &quot;🔉  &quot;}
                                - string: {text: &quot;🔊  &quot;}
                    type == &quot;source&quot;:
                      - string: {text: &quot;🎙  &quot;}
              - map:
                  &lt;&lt;: *volume</pre> <h2>SEE ALSO</h2>
<p><b>yambar-modules</b>(5), <b>yambar-particles</b>(5), <b>yambar-tags</b>(5), <b>yambar-decorations</b>(5)</p>
