---
title: "yambar-particles(5)"
name: "yambar-particles"
section: "5"
letter: "y"
url: "/docs/linux/man/5-yambar-particles/"
description: "yambar-particles – configuration file"
---

<p>yambar-particles – configuration file</p> <h2>DESCRIPTION</h2>
<p>Particles are what renders the tags provided by modules. Each particle defines its own set of configuration attributes. However, the following attributes are supported by all particles:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b>Name</b></td> <td><b>Type</b></td> <td><b>Req</b></td> <td><b>Description</b></td> </tr> <tr> <td>left-margin</td> <td>int</td> <td>no</td> <td>Space, in pixels, on the left side of the particle</td> </tr> <tr> <td>right-margin</td> <td>int</td> <td>no</td> <td>Space, in pixels, on the right side of the particle</td> </tr> <tr> <td>margin</td> <td>int</td> <td>no</td> <td>Short-hand for setting both <i>left-margin</i> and <i>right-margin</i></td> </tr> <tr> <td>font</td> <td>font</td> <td>no</td> <td>Font to use. Note that this is an inherited attribute; i.e. you can set it on e.g. a <i>list</i> particle, and it will apply to all particles in the list.</td> </tr> <tr> <td>font-shaping</td> <td>enum</td> <td>no</td> <td>font-shaping; one of <i>full</i> or <i>none</i>. When set to <i>full</i> (the default), strings will be &quot;shaped&quot; using HarfBuzz. Requires support in fcft.</td> </tr> <tr> <td>foreground</td> <td>color</td> <td>no</td> <td>Foreground (text) color. Just like <i>font</i>, this is an inherited attribute.</td> </tr> <tr> <td>on-click</td> <td>associative array/string</td> <td>no</td> <td>When set to a string, executes the string as a command when the particle is left-clicked. Tags can be used. Note that the string is <b>not</b> executed in a shell. Environment variables are not expanded. <b>~/</b> is expanded, but only in the first argument. The same applies to all attributes associated with it, below.</td> </tr> <tr> <td>on-click.left</td> <td>string</td> <td>no</td> <td>Command to execute when the particle is left-clicked.</td> </tr> <tr> <td>on-click.right</td> <td>string</td> <td>no</td> <td>Command to execute when the particle is right-clicked.</td> </tr> <tr> <td>on-click.middle</td> <td>string</td> <td>no</td> <td>Command to execute when the particle is middle-clicked.</td> </tr> <tr> <td>on-click.wheel-up</td> <td>string</td> <td>no</td> <td>Command to execute every time a 'wheel-up' event is triggered.</td> </tr> <tr> <td>on-click.wheel-down</td> <td>string</td> <td>no</td> <td>Command to execute every time a 'wheel-down' event is triggered.</td> </tr> <tr> <td>on-click.previous</td> <td>string</td> <td>no</td> <td>Command to execute when the particle is clicked with the 'previous' button.</td> </tr> <tr> <td>on-click.next</td> <td>string</td> <td>no</td> <td>Command to execute when the particle is clicked with the 'next' button.</td> </tr> <tr> <td>deco</td> <td>decoration</td> <td>no</td> <td>Decoration to apply to the particle. See <b>yambar-decorations</b>(5)</td> </tr>
</table>
 <h3>EXAMPLES:</h3>
<p><b>on-click</b> as a string (handles left click):</p> <pre>content:
  &lt;particle&gt;:
    on-click: command args</pre> <p><b>on-click</b> as an associative array (handles other buttons):</p> <pre>content:
  &lt;particle&gt;:
    on-click:
      left: command-1
      wheel-up: command-3
      wheel-down: command-4</pre> <h2>STRING</h2>
<p>This is the most basic particle. It takes a format string, consisting of free text mixed with tag specifiers.</p> <h3>CONFIGURATION</h3>
<table border="1" style="border-style: solid;"> <tr> <td><b>Name</b></td> <td><b>Type</b></td> <td><b>Req</b></td> <td><b>Description</b></td> </tr> <tr> <td>text</td> <td>string</td> <td>yes</td> <td>Format string. Tags are specified with <i>{tag_name}</i>. Some tag types have suffixes that can be appended (e.g. <i>{tag_name:suffix}</i>). See <b>yambar-modules</b>(5)).</td> </tr> <tr> <td>max</td> <td>int</td> <td>no</td> <td>Sets the rendered string's maximum length. If the final string's length exceeds this, the rendered string will be truncated, and &quot;…&quot; will be appended. Note that the trailing &quot;…&quot; is <b>included</b> in the maximum length. I.e. if you set <i>max</i> to '5', you will only get <b>4</b> characters from the string.</td> </tr>
</table>
 <h3>EXAMPLES</h3> <pre>content:
  string:
    text: &quot;hello, this is footag's value: {footag}&quot;</pre> <h2>EMPTY</h2>
<p>This particle is a place-holder. While it does not render any tags, margins and decorations are rendered.</p> <h3>CONFIGURATION</h3>
<p>None</p> <h3>EXAMPLES</h3> <pre>content:
  empty: {}</pre> <h2>LIST</h2>
<p>This particle is a list (or sequence, if you like) of other particles. It can be used to render e.g. <i>string</i> particles with different font and/or color formatting. Or ay other particle combinations.</p>
<p>But note that this means you <b>cannot</b> set any attributes on the <i>list</i> particle itself.</p> <h3>CONFIGURATION</h3>
<table border="1" style="border-style: solid;"> <tr> <td><b>Name</b></td> <td><b>Type</b></td> <td><b>Req</b></td> <td><b>Description</b></td> </tr> <tr> <td>items</td> <td>list</td> <td>yes</td> <td>List of sub particles</td> </tr> <tr> <td>left-spacing</td> <td>int</td> <td>no</td> <td>Space, in pixels, <b>between</b> the sub particles.</td> </tr> <tr> <td>right-spacing</td> <td>int</td> <td>no</td> <td>Space, in pixels, <b>between</b> the sub particles. Note: default=2</td> </tr> <tr> <td>spacing</td> <td>int</td> <td>no</td> <td>Short-hand for setting both <i>left-spacing</i> and <i>right-spacing</i></td> </tr>
</table>
 <h3>EXAMPLES</h3> <pre>content:
  list:
    spacing: 5
    items:
      - string: {text: hello}
      - string: {text: world}</pre> <p>Many times, the only attribute you need to set is <i>items</i>. In this case, there is a shorter form. Instead of:</p>
 <pre>content:
  list:
    items:
      - string: ...
      - string: ...</pre> <p>you can list the items directly:</p>
 <pre>content:
  - string: ...
  - string: ...</pre> <h2>MAP</h2>
<p>This particle maps the values of a specific tag to different particles based on conditions. A condition takes either the form of:</p>
 <pre>&lt;tag&gt; &lt;operation&gt; &lt;value&gt;</pre> <p>Or, for boolean tags:</p>
 <pre>&lt;tag&gt;</pre> <p>Where &lt;tag&gt; is the tag you would like to map, &lt;operation&gt; is one of:</p>

<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;"> ==</td> <td style="text-align: center;">!=</td> <td style="text-align: center;">&gt;=</td> <td style="text-align: center;">&gt;</td> <td style="text-align: center;">&lt;=</td> <td style="text-align: center;">&lt;</td> </tr>
</table>
<p>and &lt;value&gt; is the value you would like to compare it to. <b>If the</b> <b>value contains any non-alphanumerical characters, you must</b> <b>surround it with ' &quot; ' </b>:</p>
 <pre>&quot;hello world&quot;
&quot;@#$%&quot;</pre> <p>Negation is done with a preceding '~':</p>
 <pre>~&lt;tag&gt;
~&lt;condition&gt;</pre> <p>To match for empty strings, use ' &quot;&quot; ':</p>
 <pre>&lt;tag&gt; == &quot;&quot;</pre> <p>Furthermore, you may use the boolean operators:</p>

<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;"> &amp;&amp;</td> <td style="text-align: center;">||</td> </tr>
</table>
<p>in order to create more complex conditions:</p>
 <pre>&lt;condition1&gt; &amp;&amp; &lt;condition2&gt;</pre> <p>You may surround &lt;condition&gt; with parenthesis for clarity or specifying precedence:</p>
 <pre>(&lt;condition&gt;)
&lt;condition1&gt; &amp;&amp; (&lt;condition2&gt; || &lt;condition3&gt;)</pre> <p>In addition to explicit tag values, you can also specify a default/fallback particle.</p>
<p>Note that conditions are evaluated in the order they appear. <b>If</b> <b>multiple conditions are true, the first one will be used</b>. This means that in a configuration such as:</p>
 <pre>tx-bitrate &gt; 1000:
tx-bitrate &gt; 1000000:</pre> <p>the second condition would never run, since whenever the second condition is true, the first is also true. The correct way of doing this would be to invert the order of the conditions:</p>
 <pre>tx-bitrate &gt; 1000000:
tx-bitrate &gt; 1000:</pre> <h3>CONFIGURATION</h3>
<table border="1" style="border-style: solid;"> <tr> <td><b>Name</b></td> <td><b>Type</b></td> <td><b>Req</b></td> <td><b>Description</b></td> </tr> <tr> <td>conditions</td> <td>associative array</td> <td>yes</td> <td>An associative array of conditions (see above) mapped to particles</td> </tr> <tr> <td>default</td> <td>particle</td> <td>no</td> <td>Default particle to use, none of the conditions are true</td> </tr>
</table>
 <h3>EXAMPLES</h3> <pre>content:
  map:
    default:
      string:
        text: this is the default particle; the tag's value is now {tag_name}
    conditions:
      tag == one_value:
        string:
          text: tag's value is now one_value
      tag == another_value:
        string:
          text: tag's value is now another_value
</pre> <p>For a boolean tag:</p>
 <pre>content:
  map:
    conditions:
      tag:
        string:
        text: tag is true
      ~tag:
        string:
        text: tag is false</pre> <h2>RAMP</h2>
<p>This particle uses a range tag to index into an array of particles. This can be used for example to map volume to a volume-level icon, or a battery's capacity level to a battery indicator.</p> <h3>CONFIGURATION</h3>
<table border="1" style="border-style: solid;"> <tr> <td><b>Name</b></td> <td><b>Type</b></td> <td><b>Req</b></td> <td><b>Description</b></td> </tr> <tr> <td>tag</td> <td>string</td> <td>yes</td> <td>The range tag (name of) to use as index</td> </tr> <tr> <td>items</td> <td>list</td> <td>yes</td> <td>List of particles. Note that the tag value is <b>not</b> used as-is; its minimum and maximum values are used to map the tag's range to the particle list's range.</td> </tr> <tr> <td>min</td> <td>int</td> <td>no</td> <td>If present this will be used as a lower bound instead of the tags minimum value. Tag values falling outside the defined range will get clamped to min/max.</td> </tr> <tr> <td>max</td> <td>int</td> <td>no</td> <td>If present this will be used as an upper bound instead of the tags maximum value. Tag values falling outside the defined range will get clamped to min/max.</td> </tr>
</table>
 <h3>EXAMPLES</h3> <pre>content:
  ramp:
    tag: capacity
    items:
      - string: {text: }
      - string: {text: }
      - string: {text: }
      - string: {text: }
      - string: {text: }</pre> <h2>PROGRESS-BAR</h2>
<p>This particle renders a range tag's value as a progress bar. You control the looks of it by defining the particles to use for the progress bar's start and end, it's size, which particles to use for the range that has been completed, the range that has yet to be completed, and the particle to use as the progress bar's current value indicator.</p>
<p>This particle also supports <i>realtime</i> tags, and will then auto-update itself when needed.</p> <h3>CONFIGURATION</h3>
<table border="1" style="border-style: solid;"> <tr> <td><b>Name</b></td> <td><b>Type</b></td> <td><b>Req</b></td> <td><b>Description</b></td> </tr> <tr> <td>tag</td> <td>string</td> <td>yes</td> <td>The range or realtime tag (name of) which value will be used as the progress bar's value.</td> </tr> <tr> <td>length</td> <td>int</td> <td>yes</td> <td>The size/length of the progress bar, in characters. Note that the <i>start</i>, <i>end</i> and <i>indicator</i> particles are <b>not</b> included.</td> </tr> <tr> <td>start</td> <td>particle</td> <td>yes</td> <td>The progress bar's starting character</td> </tr> <tr> <td>end</td> <td>particle</td> <td>yes</td> <td>The progress bar's ending character</td> </tr> <tr> <td>fill</td> <td>particle</td> <td>yes</td> <td>Particle to use in the completed range</td> </tr> <tr> <td>empty</td> <td>particle</td> <td>yes</td> <td>Particle to use in the not-yet-completed range</td> </tr> <tr> <td>indicator</td> <td>particle</td> <td>yes</td> <td>Particle representing the progress bar's current value</td> </tr>
</table>
 <h3>EXAMPLES</h3> <pre>content:
  progres-bar:
    tag: tag_name
    length: 20
    start: {string: {text: ├}}
    end: {string: {text: ┤}}
    fill: {string: {text: ─}}
    empty: {string: {text: ╌}}
    indicator: {string: {text: ┼}}</pre> <h2>SEE ALSO</h2>
<p><b>yambar-tags</b>(5), <b>yambar-decorations</b>(5)</p>
