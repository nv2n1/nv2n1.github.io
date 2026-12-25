---
title: "ovs-flowviz(8)"
name: "ovs-flowviz"
section: "8"
letter: "o"
url: "/docs/linux/man/8-ovs-flowviz/"
description: "ovs-flowviz – utility for visualizing OpenFlow and datapath flows"
---

<p>ovs-flowviz – utility for visualizing OpenFlow and datapath flows</p> <h2>SYNOPSIS</h2>
<p>ovs-flowviz [-i [alias,]file | --input [alias,]file] [-c file | --config file] [-f filter | --filter filter] [-l filter | --highlight filter] [--style style] flow-type format [args…]</p><p>ovs-flowviz --help</p><h2>DESCRIPTION</h2>
<p><b>ovs-flowviz</b> helps visualize OpenFlow and datapath flow dumps in different formats in order to make them more easily understood.</p>
<p><b>ovs-flowviz</b> reads flows from <b>stdin</b> or from a <i>file</i> specified by the <b>--input</b> option, filters them, highlights them, and finally outputs them in one of the predefined <i>format</i>s.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h, --help</b></dt> 
<dd>Print a brief help message to the console.</dd>
</dl><dl> 
<dt><b>-i [&lt;alias&gt;,]&lt;file&gt;, --input [&lt;alias&gt;,]&lt;file&gt;</b></dt> 
<dd>File to read flows from. If not provided, <b>ovs-flowviz</b> will read flows from stdin. <p>This option can be specified multiple times. The file path can prepended by an alias that will be shown in the output. For example: <b>--input node1,/path/to/file1 --input node2,/path/to/file2</b></p> </dd>
</dl><dl> 
<dt><b>-c &lt;file&gt;, --config &lt;file&gt;</b></dt> 
<dd>Style configuration file to use, overriding the default one. Styles defined in the style configuration file can be selected using the <b>--style</b> option. <p>For more details on the style configuration file, see the Style Configuration File section below.</p> </dd>
</dl><dl> 
<dt><b>-f &lt;filter&gt;, --filter &lt;filter&gt;</b></dt> 
<dd>Flow filter expression. Only those flows matching the expression will be shown (although some formats implement filtering differently, see the Datapath tree format section below). <p>The filtering syntax is detailed in Filtering Syntax.</p> </dd>
</dl><dl> 
<dt><b>-l &lt;filter&gt;, --highlight &lt;filter&gt;</b></dt> 
<dd>Highlight the flows that match the provided <i>filter</i> expression. <p>The filtering syntax is detailed in Filtering Syntax.</p> </dd>
</dl><dl> 
<dt><b>--style &lt;style&gt;</b></dt> 
<dd>Style. The selected <i>style</i> must be defined in the style configuration file.</dd>
</dl><dl> 
<dt><b>flow-type</b></dt> 
<dd><b>openflow</b> or <b>datapath</b>.</dd>
</dl><dl> 
<dt><b>format</b></dt> 
<dd>See the Supported formats section.</dd>
</dl><h2>SUPPORTED FORMATS</h2>
<p><b>ovs-flowviz</b> supports several visualization formats for both OpenFlow and datapath flows:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Flow Type</td> <td style="border-right-style: solid;">Format</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Both</td> <td style="border-right-style: solid;">console</td> <td>Prints the flows in a configurable, colorful style in the console.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Both</td> <td style="border-right-style: solid;">json</td> <td>Prints the flows in JSON format.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Both</td> <td style="border-right-style: solid;">html</td> <td>Prints the flows in an HTML list.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">OpenFlow</td> <td style="border-right-style: solid;">cookie</td> <td>Prints the flows in the console sorted by cookie.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">OpenFlow</td> <td style="border-right-style: solid;">logic</td> <td>Prints the logical structure of flows in the console.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Datapath</td> <td style="border-right-style: solid;">tree</td> <td>Prints the flows as a tree structure arranged by <b>recirc_id</b> and <b>in_port</b>.</td> </tr> <tr> <td style="border-right-style: solid;">Datapath</td> <td style="border-right-style: solid;">graph</td> <td>Prints a graphviz graph of the flows arranged by <b>recirc_id</b> and <b>in_port</b>.</td> </tr>
</table> <h3>Console format</h3>
<p>The <b>console</b> format works for both OpenFlow and datapath flow types, and prints flows in the terminal using the style determined by the <b>--style</b> option.</p>
<p>Arguments:</p> <dl> 
<dt><b>-h, --heat-map</b></dt> 
<dd>Color of the packet and byte counters to reflect their relative size. The color gradient goes through the following colors: blue (coldest, lowest), cyan, green, yellow, red (hottest, highest) <p>Note filtering is applied before the range is calculated.</p> </dd>
</dl><h3>JSON format</h3>
<p>The <b>json</b> format works for both OpenFlow and datapath flow types, and prints flows in JSON format. See the JSON Syntax section for more details.</p> <h3>HTML format</h3>
<p>The <b>html</b> format works for both OpenFlow and datapath flows, and prints flows in an HTML table that offers some basic interactivity. OpenFlow flows are sorted in tables and datapath flows are arranged in flow trees (see Datapath tree format for more details).</p>
<p>Styles defined via Style Configuration File and selected via <b>--style</b> option also apply to the <b>html</b> format.</p> <h3>OpenFlow cookie format</h3>
<p>The OpenFlow <b>cookie</b> format is similar to the <b>console</b> format but instead of arranging the flows by table, it arranges the flows by cookie.</p> <h3>OpenFlow logic format</h3>
<p>The OpenFlow <b>logic</b> format helps visualize the logic structure of OpenFlow pipelines by arranging flows into <i>logical blocks</i>. A logical block is a set of flows that have:</p> <ul> <li>Same <b>priority</b>.</li> <li>Match on the same fields (regardless of the match value and mask).</li> <li>Execute the same actions (regardless of the actions’ arguments, except for resubmit and output).</li> <li>Optionally, the <b>cookie</b> can be included as part of the logical flow.</li>
</ul><p>Arguments:</p> <dl> 
<dt><b>-s, --show-flows</b></dt> 
<dd>Show all the flows under each logical block.</dd>
</dl><dl> 
<dt><b>-d, --ovn-detrace</b></dt> 
<dd>Use ovn-detrace.py script to extract cookie information (implies ‘-c’).</dd>
</dl><dl> 
<dt><b>-c, --cookie</b></dt> 
<dd>Consider the cookie in the logical block.</dd>
</dl><dl> 
<dt><b>--ovn-detrace-path &lt;path&gt;</b></dt> 
<dd>Use an alternative path to search for ovn_detrace.py.</dd>
</dl><dl> 
<dt><b>--ovnnb-db &lt;conn&gt;</b></dt> 
<dd>OVN NB database connection method (implies ‘-d’). Default: “unix:/var/run/ovn/ovnnb_db.sock”.</dd>
</dl><dl> 
<dt><b>--ovnsb-db &lt;conn&gt;</b></dt> 
<dd>OVN SB database connection method (implies ‘-d’). Default: “unix:/var/run/ovn/ovnsb_db.sock”.</dd>
</dl><dl> 
<dt><b>--o &lt;filter&gt;, --ovn-filter &lt;filter&gt;</b></dt> 
<dd>Specify the filter to be run on the ovn-detrace information. Syntax: python regular expression (See &lt;https://docs.python.org/3/library/re.html&gt;).</dd>
</dl><dl> 
<dt><b>-h, --heat-map</b></dt> 
<dd>Change the color of the packet and byte counters to reflect their relative size. The color gradient goes through the following colors: blue (coldest, lowest), cyan, green, yellow, red (hottest, highest) <p>Note filtering is applied before the range is calculated.</p> </dd>
</dl><h3>Datapath tree format</h3>
<p>The datapath <b>tree</b> format arranges datapath flows in a hierarchical tree. The tree is comprised of blocks with the same <b>recirc_id</b> and <b>in_port</b>. Within those blocks, flows with the same action are combined. And matches which are the same are omitted to reduce the visual noise.</p>
<p>When a flow’s actions includes the <b>recirc()</b> action with a specific <b>recirc_id</b>, flows matching on that <b>recirc_id</b> and the same <b>in_port</b> are listed below. This is done recursively for all actions.</p>
<p>The result is a hierarchical representation that shows how actions are related to each other via recirculation. Note that flows with a specific non-zero <b>recirc_id</b> are listed below each group of flows that have a corresponding <b>recirc()</b> action. Therefore, the output contains duplicated flows and can be verbose.</p>
<p>Filtering works in a slightly different way for datapath flow trees. Unlike other formats where a filter simply removes non-matching flows, the output of a filtered datapath flow tree will show full sub-trees that contain at least one flow that satisfies the filter.</p>
<p>The <b>html</b> format prints this same tree as an interactive HTML table and the <b>graph</b> format shows the same tree as a graphviz graph.</p> <h3>Datapath graph format</h3>
<p>The datapath <b>graph</b> generates a graphviz visual representation of the same tree-like flow hierarchy that the <b>tree</b> format prints.</p>
<p>Arguments:</p> <dl> 
<dt><b>-h, --html</b></dt> 
<dd>Print the graphviz format as an svg image alongside an interactive HTML table of flows.</dd>
</dl><h2>JSON SYNTAX</h2>
<p>Printing a single-file OpenFlow or datapath dump without PMD thread blocks in <b>json</b> format results in a list of JSON objects, each representing a flow.</p>
<p>This list can be found inside one or more levels of JSON dictionaries if multiple files are processed (filename used as key) or if PMD thread blocks are found in datapath flows (name of the thread used as key).</p>
<p>Each flow object includes the following keys:</p> <dl> 
<dt><b>orig</b></dt> 
<dd>Original flow string.</dd> 
<dt><b>info</b></dt> 
<dd>Object with the flow information such as: cookie, duration, table, n_packets, n_bytes, etc.</dd> 
<dt><b>match</b></dt> 
<dd>Object with the flow match. For each match, the object contains a key-value where the key is the name of the match as defined in <b><a href="/docs/linux/man/7-ovs-fields/">ovs-fields</a>(7)</b> and <b><a href="/docs/linux/man/8-ovs-ofctl/">ovs-ofctl</a>(8)</b>, and the value represents the match value. The way each value is represented depends on its type. See Value representation.</dd> 
<dt><b>actions</b></dt> 
<dd>List of action objects. Each action is represented by an JSON object that has one key and one value. The key corresponds to the action name. The value represents the arguments of the key. See Action representation.</dd> 
<dt><b>ufid</b></dt> 
<dd>The UFID (datapath flows only).</dd>
</dl><h3>Value representation</h3>
<p>Values are represented differently depending on their type:</p> <ul> <li>Flags: The value of flags is <b>true</b>.</li> <li>Decimal / Hexadecimal: Represented by their integer value. If they support masking, represented by a dictionary with two keys: <b>value</b> contains the field value and <b>mask</b> contains the mask. Both are integers.</li> <li>Ethernet: Represented by a string: <b>{address}[/{mask}]</b></li> <li>IPv4 / IPv6: Represented by a string <b>{address}[/{mask}]</b></li> <li>Registers: Represented by a dictionary with three keys: <b>field`</b> contains the field value (string), <b>start</b>, and <b>end</b> represent the first and last bit of the register value.</li>
</ul><p>For example, the register</p> 
<pre>NXM_NX_REG10[0..15]
</pre>
<p>is represented as</p> 
<pre>{
    &quot;field&quot;: &quot;NXM_NX_REG10&quot;,
    &quot;start&quot;: 0,
    &quot;end&quot;: 15
},
</pre>
<h3>Action representation</h3>
<p>Actions are generally represented by an object that has a single key and value. The key is the action name as defined <b><a href="/docs/linux/man/7-ovs-actions/">ovs-actions</a>(7)</b>.</p>
<p>The value of actions that have no arguments (such as <b>drop</b>) is (boolean) <b>true</b>.</p>
<p>The value of actions that have a list of arguments (e.g: <b>resubmit([port],[table],[ct])</b>) is an object that has the name of the argument as key. The argument names for each action is defined in ovs-actions. For example, the action</p> 
<pre>resubmit(,10)
</pre>
<p>is represented as</p> 
<pre>{
    &quot;resubmit&quot;: {
        &quot;port&quot;: &quot;&quot;,
        &quot;table&quot;: 10
    }
}
</pre>
<p>The value of actions that have a key-word list as arguments (e.g: <b>ct([argument])</b>) is an object whose keys correspond to the keys defined in <b><a href="/docs/linux/man/7-ovs-actions/">ovs-actions</a>(7)</b>. The way values are represented depends on the type of the argument. For example, the action</p> 
<pre>ct(table=14,zone=NXM_NX_REG12[0..15],nat)
</pre>
<p>is represented as</p> 
<pre>{
    &quot;ct&quot;: {
        &quot;table&quot;: 14,
        &quot;zone&quot;: {
            &quot;field&quot;: &quot;NXM_NX_REG12&quot;,
            &quot;start&quot;: 0,
            &quot;end&quot;: 15
        },
        &quot;nat&quot;: true
    }
}
</pre>
<h2>STYLE CONFIGURATION FILE</h2>
<p>The style configuration file is selected via the <b>--config</b> option and has INI syntax. It can define any number of styles to be used by both <b>console</b> and <b>html</b> formats. Once defined in the configuration file, formats are selected using the <b>--style</b> option.</p>
<p>INI sections are used to define styles, <b>[styles.mystyle]</b> defines a style called <i>mystle</i>. Within a section styles can be defined as:</p> 
<pre>[FORMAT].[PORTION].[SELECTOR].[ELEMENT] = [VALUE]
</pre>
<dl> 
<dt><b>FORMAT</b></dt> 
<dd>Either <b>console</b> or <b>html</b></dd> 
<dt><b>PORTION</b></dt> 
<dd>Part of the key-value the style applies to: <b>key</b> to indicate the key part of a key-value, <b>value</b> to indicate the value part of a key-value, <b>flag</b> to indicate a single flag or <b>delim</b> to indicate delimiters such as parentheses, brackets, etc.</dd> 
<dt><b>SELECTOR</b></dt> 
<dd>Select the key-value the style applies to: <b>highlighted</b> to indicate highlighted key-values, <b>type.&lt;type&gt;</b> to indicate certain types such as <b>IPAddress</b> or <b>EthMask</b> or <b>&lt;keyname&gt;</b> to select a particular key name.</dd> 
<dt><b>ELEMENT</b></dt> 
<dd>Select the style element to modify: <b>color</b> or <b>underline</b> (only for <b>console</b> format).</dd> 
<dt><b>VALUE</b></dt> 
<dd>Ether a color hex, other color names defined in the rich python library (&lt;https://rich.readthedocs.io/en/stable/appendix/colors.html&gt;) or <b>true</b> if the element is <b>underline</b>.</dd>
</dl><p>A default configuration file is shipped with <b>ovs-flowviz</b> and its path is printed in the <b>--help</b> output. A detailed description of the syntax alongside some examples are available there.</p> <h2>FILTERING SYNTAX</h2>
<p><b>ovs-flowviz</b> provides rich highlighting and filtering. The special command <b>ovs-flowviz filter</b> dumps the filtering syntax:</p> 
<pre>$ ovs-flowviz filter
Filter Syntax
*************
   [! | not ] {key}[[.subkey]...] [OPERATOR] {value})] [LOGICAL OPERATOR] ...
  Comparison operators:
      =   equality
      &lt;   less than
      &gt;   more than
      ~=  masking (valid for IP and Ethernet fields)
  Logical operators:
      !{expr}:  NOT
      {expr} &amp;&amp; {expr}: AND
      {expr} || {expr}: OR
  Matches and flow metadata:
      To compare against a match or info field, use the field directly, e.g:
          priority=100
          n_bytes&gt;10
      Use simple keywords for flags:
          tcp and ip_src=192.168.1.1
  Actions:
      Actions values might be dictionaries, use subkeys to access individual
      values, e.g:
          output.port=3
      Use simple keywords for flags
          drop
  Examples of valid filters:
      nw_addr~=192.168.1.1 &amp;&amp; (tcp_dst=80 || tcp_dst=443)
      arp=true &amp;&amp; !arp_tsa=192.168.1.1
      n_bytes&gt;0 &amp;&amp; drop=true
</pre>
<p>Example expressions:</p> 
<pre>n_bytes &gt; 0 and drop
nw_src~=192.168.1.1 or arp.tsa=192.168.1.1
! tcp &amp;&amp; output.port=2
</pre>
<h2>EXAMPLES</h2>
<p>Print OpenFlow flows sorted by cookie adding OVN data to each one:</p> 
<pre>$ ovs-flowviz -i flows.txt openflow cookie --ovn-detrace
</pre>
<p>Print OpenFlow logical structure, showing the flows and heat-map:</p> 
<pre>$ ovs-flowviz -i flows.txt openflow logic --show-flows --heat-map
</pre>
<p>Display OpenFlow flows in HTML format with “light” style and highlight drops:</p> 
<pre>$ ovs-flowviz -i flows.txt --style &quot;light&quot; --highlight &quot;n_packets &gt; 0 and drop&quot; openflow html &gt; flows.html
</pre>
<p>Display the datapath flows in an interactive graphviz + HTML view:</p> 
<pre>$ ovs-flowviz -i flows.txt datapath graph --html &gt; flows.html
</pre>
<p>Display the datapath flow trees that lead to packets being sent to port 10:</p> 
<pre>$ ovs-flowviz -i flows.txt --filter &quot;output.port=10&quot; datapath tree
</pre>
<h2>Author</h2>
<p>The Open vSwitch Development Community</p> <h2>Copyright</h2>
<p>2016-2024, The Open vSwitch Development Community</p>
