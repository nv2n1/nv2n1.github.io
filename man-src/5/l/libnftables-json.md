---
title: "libnftables-json(5)"
name: "libnftables-json"
section: "5"
letter: "l"
url: "/docs/linux/man/5-libnftables-json/"
description: "libnftables-json – Supported JSON schema by libnftables"
---

<p>libnftables-json – Supported JSON schema by libnftables</p> <h2>SYNOPSIS</h2>
<p>{ "nftables": [ OBJECTS ] }</p><p>OBJECTS := LIST_OBJECTS | CMD_OBJECTS</p><p>LIST_OBJECTS := LIST_OBJECT [ , LIST_OBJECTS ]</p><p>CMD_OBJECTS := CMD_OBJECT [ , CMD_OBJECTS ]</p><p>CMD_OBJECT := { CMD: LIST_OBJECT } | METAINFO_OBJECT</p><p>CMD := "add" | "replace" | "create" | "insert" | "delete" | "list" | "reset" | "flush" | "rename"</p><p>LIST_OBJECT := TABLE | CHAIN | RULE | SET | MAP | ELEMENT | FLOWTABLE | COUNTER | QUOTA | CT_HELPER | LIMIT | METAINFO_OBJECT | CT_TIMEOUT | CT_EXPECTATION</p><h2>DESCRIPTION</h2>
<p>libnftables supports JSON formatted input and output. This is implemented as an alternative frontend to the standard CLI syntax parser, therefore basic behaviour is identical and, for (almost) any operation available in standard syntax, there should be an equivalent one in JSON.</p>
<p>JSON input may be provided in a single string as parameter to <b>nft_run_cmd_from_buffer()</b> or in a file identified by the <i>filename</i> parameter of the <b>nft_run_cmd_from_filename()</b> function.</p>
<p>JSON output has to be enabled via the <b>nft_ctx_output_set_json()</b> function, turning library standard output into JSON format. Error output remains unaffected.</p> <h2>GLOBAL STRUCTURE</h2>
<p>In general, any JSON input or output is enclosed in an object with a single property named <i>nftables</i>. Its value is an array containing commands (for input) or ruleset elements (for output).</p>
<p>A command is an object with a single property whose name identifies the command. Its value is a ruleset element - basically identical to output elements, apart from certain properties which may be interpreted differently or are required when output generally omits them.</p> <h2>METAINFO OBJECT</h2>
<p>In output, the first object in an <b>nftables</b> array is a special one containing library information. Its content is as follows:</p>
 <pre><b>{ &quot;metainfo&quot;: {</b>
<b>        &quot;version&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;release_name&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;json_schema_version&quot;:</b> <i>NUMBER</i>
<b>}}</b></pre> <p>The values of <b>version</b> and <b>release_name</b> properties are equal to the package version and release name as printed by <b>nft -v</b>. The value of the <b>json_schema_version</b> property is an integer indicating the schema version.</p>
<p>If supplied in library input, the parser will verify the <b>json_schema_version</b> value to not exceed the internally hardcoded one (to make sure the given schema is fully understood). In future, a lower number than the internal one may activate compatibility mode to parse outdated and incompatible JSON input.</p> <h2>COMMAND OBJECTS</h2>
<p>The structure accepts an arbitrary amount of commands which are interpreted in order of appearance. For instance, the following standard syntax input:</p>
 <pre>flush ruleset
add table inet mytable
add chain inet mytable mychain
add rule inet mytable mychain tcp dport 22 accept</pre> <p>translates into JSON as such:</p>
 <pre>{ &quot;nftables&quot;: [
        { &quot;flush&quot;: { &quot;ruleset&quot;: null }},
        { &quot;add&quot;: { &quot;table&quot;: {
                        &quot;family&quot;: &quot;inet&quot;,
                        &quot;name&quot;: &quot;mytable&quot;
        }}},
        { &quot;add&quot;: { &quot;chain&quot;: {
                        &quot;family&quot;: &quot;inet&quot;,
                        &quot;table&quot;: &quot;mytable&quot;,
                        &quot;name&quot;: &quot;mychain&quot;
        }}},
        { &quot;add&quot;: { &quot;rule&quot;: {
                        &quot;family&quot;: &quot;inet&quot;,
                        &quot;table&quot;: &quot;mytable&quot;,
                        &quot;chain&quot;: &quot;mychain&quot;,
                        &quot;expr&quot;: [
                                { &quot;match&quot;: {
                                        &quot;op&quot;: &quot;==&quot;,
                                        &quot;left&quot;: { &quot;payload&quot;: {
                                                        &quot;protocol&quot;: &quot;tcp&quot;,
                                                        &quot;field&quot;: &quot;dport&quot;
                                        }},
                                        &quot;right&quot;: 22
                                }},
                                { &quot;accept&quot;: null }
                        ]
        }}}
]}</pre> <h3>ADD</h3> <pre><b>{ &quot;add&quot;:</b> <i>ADD_OBJECT</i> <b>}</b>
<i>ADD_OBJECT</i> := <i>TABLE</i> | <i>CHAIN</i> | <i>RULE</i> | <i>SET</i> | <i>MAP</i> | <i>ELEMENT</i> |
                <i>FLOWTABLE</i> | <i>COUNTER</i> | <i>QUOTA</i> | <i>CT_HELPER</i> | <i>LIMIT</i> |
                <i>CT_TIMEOUT</i> | <i>CT_EXPECTATION</i></pre> <p>Add a new ruleset element to the kernel.</p> <h3>REPLACE</h3> <pre><b>{ &quot;replace&quot;:</b> <i>RULE</i> <b>}</b></pre> <p>Replace a rule. In <i>RULE</i>, the <b>handle</b> property is mandatory and identifies the rule to be replaced.</p> <h3>CREATE</h3> <pre><b>{ &quot;create&quot;:</b> <i>ADD_OBJECT</i> <b>}</b></pre> <p>Identical to <b>add</b> command, but returns an error if the object already exists.</p> <h3>INSERT</h3> <pre><b>{ &quot;insert&quot;:</b> <i>RULE</i> <b>}</b></pre> <p>This command is identical to <b>add</b> for rules, but instead of appending the rule to the chain by default, it inserts at first position. If a <b>handle</b> or <b>index</b> property is given, the rule is inserted before the rule identified by those properties.</p> <h3>DELETE</h3> <pre><b>{ &quot;delete&quot;:</b> <i>ADD_OBJECT</i> <b>}</b></pre> <p>Delete an object from the ruleset. Only the minimal number of properties required to uniquely identify an object is generally needed in <i>ADD_OBJECT</i>. For most ruleset elements, this is <b>family</b> and <b>table</b> plus either <b>handle</b> or <b>name</b> (except rules since they don’t have a name).</p> <h3>LIST</h3> <pre><b>{ &quot;list&quot;:</b> <i>LIST_OBJECT</i> <b>}</b>
<i>LIST_OBJECT</i> := <i>TABLE</i> | <i>TABLES</i> | <i>CHAIN</i> | <i>CHAINS</i> | <i>SET</i> | <i>SETS</i> |
                 <i>MAP</i> | <i>MAPS | COUNTER</i> | <i>COUNTERS</i> | <i>QUOTA</i> | <i>QUOTAS</i> |
                 <i>CT_HELPER</i> | <i>CT_HELPERS</i> | <i>LIMIT</i> | <i>LIMITS</i> | <i>RULESET</i> |
                 <i>METER</i> | <i>METERS</i> | <i>FLOWTABLE</i> | <i>FLOWTABLES</i> |
                 <i>CT_TIMEOUT</i> | <i>CT_EXPECTATION</i></pre> <p>List ruleset elements. The plural forms are used to list all objects of that kind, optionally filtered by <b>family</b> and for some, also <b>table</b>.</p> <h3>RESET</h3> <pre><b>{ &quot;reset&quot;:</b> <i>RESET_OBJECT</i> <b>}</b>
<i>RESET_OBJECT</i> := <i>COUNTER</i> | <i>COUNTERS</i> | <i>QUOTA</i> | <i>QUOTAS</i> | <i>RULE</i> | <i>RULES</i> | <i>SET</i> | <i>MAP</i> | <i>ELEMENT</i></pre> <p>Reset state in suitable objects, i.e. zero their internal counter.</p> <h3>FLUSH</h3> <pre><b>{ &quot;flush&quot;:</b> <i>FLUSH_OBJECT</i> <b>}</b>
<i>FLUSH_OBJECT</i> := <i>TABLE</i> | <i>CHAIN</i> | <i>SET</i> | <i>MAP</i> | <i>METER</i> | <i>RULESET</i></pre> <p>Empty contents in given object, e.g. remove all chains from given <b>table</b> or remove all elements from given <b>set</b>.</p> <h3>RENAME</h3> <pre><b>{ &quot;rename&quot;:</b> <i>CHAIN</i> <b>}</b></pre> <p>Rename a chain. The new name is expected in a dedicated property named <b>newname</b>.</p> <h2>RULESET ELEMENTS</h2> <h3>RULESET</h3> <pre><b>{ &quot;ruleset&quot;:</b> <i>RULSET_PROPERTIES</i> <b>}</b>
<i>RULESET_PROPERTIES</i> := <b>null</b> | <b>{ &quot;family&quot;:</b> <i>STRING</i> <b>}</b></pre> <p>This is a special object for use with <b>list</b> and <b>flush</b> commands which will then operate on either the whole ruleset or the parts of it belonging to the given family.</p> <h3>TABLE</h3> <pre><b>{ &quot;table&quot;: {</b>
<b>        &quot;family&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;name&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;handle&quot;:</b> <i>NUMBER</i><b>,</b>
<b>        &quot;flags&quot;:</b> <i>TABLE_FLAGS</i>
<b>}}</b>
<i>TABLE_FLAGS</i> := <i>TABLE_FLAG</i> | <b>[</b> <i>TABLE_FLAG_LIST</i> <b>]</b>
<i>TABLE_FLAG_LIST</i> := <i>TABLE_FLAG</i> [<b>,</b> <i>TABLE_FLAG_LIST</i> ]
<i>TABLE_FLAG</i> := <b>&quot;dormant&quot;</b> | <b>&quot;owner&quot;</b> | <b>&quot;persist&quot;</b></pre> <p>This object describes a table.</p>
<p><b>family</b></p>
<p>The table’s family, e.g. <b>&quot;ip&quot;</b> or <b>&quot;ip6&quot;</b>.</p>
<p><b>name</b></p>
<p>The table’s name.</p>
<p><b>handle</b></p>
<p>The table’s handle. In input, it is used only in <b>delete</b> command as alternative to <b>name</b>.</p>
<p><b>flags</b></p>
<p>The table’s flags.</p> <h3>CHAIN</h3> <pre><b>{ &quot;chain&quot;: {</b>
<b>        &quot;family&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;table&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;name&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;newname&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;handle&quot;:</b> <i>NUMBER</i><b>,</b>
<b>        &quot;type&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;hook&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;prio&quot;:</b> <i>NUMBER</i><b>,</b>
<b>        &quot;dev&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;policy&quot;:</b> <i>STRING</i>
<b>}}</b></pre> <p>This object describes a chain.</p>
<p><b>family</b></p>
<p>The table’s family.</p>
<p><b>table</b></p>
<p>The table’s name.</p>
<p><b>name</b></p>
<p>The chain’s name.</p>
<p><b>handle</b></p>
<p>The chain’s handle. In input, it is used only in <b>delete</b> command as alternative to <b>name</b>.</p>
<p><b>newname</b></p>
<p>A new name for the chain, only relevant in the <b>rename</b> command.</p>
<p>The following properties are required for base chains:</p>
<p><b>type</b></p>
<p>The chain’s type.</p>
<p><b>hook</b></p>
<p>The chain’s hook.</p>
<p><b>prio</b></p>
<p>The chain’s priority.</p>
<p><b>dev</b></p>
<p>The chain’s bound interface (if in the netdev family).</p>
<p><b>policy</b></p>
<p>The chain’s policy.</p> <h3>RULE</h3> <pre><b>{ &quot;rule&quot;: {</b>
<b>        &quot;family&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;table&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;chain&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;expr&quot;: [</b> <i>STATEMENTS</i> <b>],</b>
<b>        &quot;handle&quot;:</b> <i>NUMBER</i><b>,</b>
<b>        &quot;index&quot;:</b> <i>NUMBER</i><b>,</b>
<b>        &quot;comment&quot;:</b> <i>STRING</i>
<b>}}</b>
<i>STATEMENTS</i> := <i>STATEMENT</i> [<b>,</b> <i>STATEMENTS</i> ]</pre> <p>This object describes a rule. Basic building blocks of rules are statements. Each rule consists of at least one.</p>
<p><b>family</b></p>
<p>The table’s family.</p>
<p><b>table</b></p>
<p>The table’s name.</p>
<p><b>chain</b></p>
<p>The chain’s name.</p>
<p><b>expr</b></p>
<p>An array of statements this rule consists of. In input, it is used in <b>add</b>/<b>insert</b>/<b>replace</b> commands only.</p>
<p><b>handle</b></p>
<p>The rule’s handle. In <b>delete</b>/<b>replace</b> commands, it serves as an identifier of the rule to delete/replace. In <b>add</b>/<b>insert</b> commands, it serves as an identifier of an existing rule to append/prepend the rule to.</p>
<p><b>index</b></p>
<p>The rule’s position for <b>add</b>/<b>insert</b> commands. It is used as an alternative to <b>handle</b> then.</p>
<p><b>comment</b></p>
<p>Optional rule comment.</p> <h3>SET / MAP</h3> <pre><b>{ &quot;set&quot;: {</b>
<b>        &quot;family&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;table&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;name&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;handle&quot;:</b> <i>NUMBER</i><b>,</b>
<b>        &quot;type&quot;:</b> <i>SET_TYPE</i><b>,</b>
<b>        &quot;policy&quot;:</b> <i>SET_POLICY</i><b>,</b>
<b>        &quot;flags&quot;:</b> <i>SET_FLAGS</i><b>,</b>
<b>        &quot;elem&quot;:</b> <i>SET_ELEMENTS</i><b>,</b>
<b>        &quot;timeout&quot;:</b> <i>NUMBER</i><b>,</b>
<b>        &quot;gc-interval&quot;:</b> <i>NUMBER</i><b>,</b>
<b>        &quot;size&quot;:</b> <i>NUMBER</i><b>,</b>
<b>        &quot;auto-merge&quot;:</b> <i>BOOLEAN</i>
<b>}}</b>
<b>{ &quot;map&quot;: {</b>
<b>        &quot;family&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;table&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;name&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;handle&quot;:</b> <i>NUMBER</i><b>,</b>
<b>        &quot;type&quot;:</b> <i>SET_TYPE</i><b>,</b>
<b>        &quot;map&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;policy&quot;:</b> <i>SET_POLICY</i><b>,</b>
<b>        &quot;flags&quot;:</b> <i>SET_FLAGS</i><b>,</b>
<b>        &quot;elem&quot;:</b> <i>SET_ELEMENTS</i><b>,</b>
<b>        &quot;timeout&quot;:</b> <i>NUMBER</i><b>,</b>
<b>        &quot;gc-interval&quot;:</b> <i>NUMBER</i><b>,</b>
<b>        &quot;size&quot;:</b> <i>NUMBER</i><b>,</b>
<b>        &quot;auto-merge&quot;:</b> <i>BOOLEAN</i>
<b>}}</b>
<i>SET_TYPE</i> := <i>STRING</i> | <b>[</b> <i>SET_TYPE_LIST</i> <b>]</b> | <b>{ &quot;typeof&quot;:</b> <i>EXPRESSION</i> <b>}</b>
<i>SET_TYPE_LIST</i> := <i>STRING</i> [<b>,</b> <i>SET_TYPE_LIST</i> ]
<i>SET_POLICY</i> := <b>&quot;performance&quot;</b> | <b>&quot;memory&quot;</b>
<i>SET_FLAGS</i> := <i>SET_FLAG</i> | <b>[</b> <i>SET_FLAG_LIST</i> <b>]</b>
<i>SET_FLAG_LIST</i> := <i>SET_FLAG</i> [<b>,</b> <i>SET_FLAG_LIST</i> ]
<i>SET_FLAG</i> := <b>&quot;constant&quot;</b> | <b>&quot;interval&quot;</b> | <b>&quot;timeout&quot;</b>
<i>SET_ELEMENTS</i> := <i>EXPRESSION</i> | <b>[</b> <i>EXPRESSION_LIST</i> <b>]</b>
<i>EXPRESSION_LIST</i> := <i>EXPRESSION</i> [<b>,</b> <i>EXPRESSION_LIST</i> ]</pre> <p>These objects describe a named set or map. Maps are a special form of sets in that they translate a unique key to a value.</p>
<p><b>family</b></p>
<p>The table’s family.</p>
<p><b>table</b></p>
<p>The table’s name.</p>
<p><b>name</b></p>
<p>The set’s name.</p>
<p><b>handle</b></p>
<p>The set’s handle. For input, it is used in the <b>delete</b> command only.</p>
<p><b>type</b></p>
<p>The set’s datatype, see below.</p>
<p><b>map</b></p>
<p>Type of values this set maps to (i.e. this set is a map).</p>
<p><b>policy</b></p>
<p>The set’s policy.</p>
<p><b>flags</b></p>
<p>The set’s flags.</p>
<p><b>elem</b></p>
<p>Initial set element(s), see below.</p>
<p><b>timeout</b></p>
<p>Element timeout in seconds.</p>
<p><b>gc-interval</b></p>
<p>Garbage collector interval in seconds.</p>
<p><b>size</b></p>
<p>Maximum number of elements supported.</p>
<p><b>auto-merge</b></p>
<p>Automatic merging of adjacent/overlapping set elements in interval sets.</p>
<p><b>TYPE</b> <br/>
</p> <p>The set type might be a string, such as <b>&quot;ipv4_addr&quot;</b>, an array consisting of strings (for concatenated types) or a <b>typeof</b> object containing an expression to extract the type from.</p> <p><b>ELEM</b> <br/>
</p> <p>A single set element might be given as string, integer or boolean value for simple cases. If additional properties are required, a formal <b>elem</b> object may be used.</p>
<p>Multiple elements may be given in an array.</p> <h3>ELEMENT</h3> <pre><b>{ &quot;element&quot;: {</b>
<b>        &quot;family&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;table&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;name&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;elem&quot;:</b> <i>SET_ELEM</i>
<b>}}</b>
<i>SET_ELEM</i> := <i>EXPRESSION</i> | <b>[</b> <i>EXPRESSION_LIST</i> <b>]</b>
<i>EXPRESSION_LIST</i> := <i>EXPRESSION</i> [<b>,</b> <i>EXPRESSION</i> ]</pre> <p>Manipulate element(s) in a named set.</p>
<p><b>family</b></p>
<p>The table’s family.</p>
<p><b>table</b></p>
<p>The table’s name.</p>
<p><b>name</b></p>
<p>The set’s name.</p>
<p><b>elem</b></p>
<p>See elem property of set object.</p> <h3>FLOWTABLE</h3> <pre><b>{ &quot;flowtable&quot;: {</b>
<b>        &quot;family&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;table&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;name&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;handle&quot;:</b> <i>NUMBER</i><b>,</b>
<b>        &quot;hook&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;prio&quot;:</b> <i>NUMBER</i><b>,</b>
<b>        &quot;dev&quot;:</b> <i>FT_INTERFACE</i>
<b>}}</b>
<i>FT_INTERFACE</i> := <i>STRING</i> | <b>[</b> <i>FT_INTERFACE_LIST</i> <b>]</b>
<i>FT_INTERFACE_LIST</i> := <i>STRING</i> [<b>,</b> <i>STRING</i> ]</pre> <p>This object represents a named flowtable.</p>
<p><b>family</b></p>
<p>The table’s family.</p>
<p><b>table</b></p>
<p>The table’s name.</p>
<p><b>name</b></p>
<p>The flow table’s name.</p>
<p><b>handle</b></p>
<p>The flow table’s handle. In input, it is used by the <b>delete</b> command only.</p>
<p><b>hook</b></p>
<p>The flow table’s hook.</p>
<p><b>prio</b></p>
<p>The flow table’s priority.</p>
<p><b>dev</b></p>
<p>The flow table’s interface(s).</p> <h3>COUNTER</h3> <pre><b>{ &quot;counter&quot;: {</b>
<b>        &quot;family&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;table&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;name&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;handle&quot;:</b> <i>NUMBER</i><b>,</b>
<b>        &quot;packets&quot;:</b> <i>NUMBER</i><b>,</b>
<b>        &quot;bytes&quot;:</b> <i>NUMBER</i>
<b>}}</b></pre> <p>This object represents a named counter.</p>
<p><b>family</b></p>
<p>The table’s family.</p>
<p><b>table</b></p>
<p>The table’s name.</p>
<p><b>name</b></p>
<p>The counter’s name.</p>
<p><b>handle</b></p>
<p>The counter’s handle. In input, it is used by the <b>delete</b> command only.</p>
<p><b>packets</b></p>
<p>Packet counter value.</p>
<p><b>bytes</b></p>
<p>Byte counter value.</p> <h3>QUOTA</h3> <pre><b>{ &quot;quota&quot;: {</b>
<b>        &quot;family&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;table&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;name&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;handle&quot;:</b> <i>NUMBER</i><b>,</b>
<b>        &quot;bytes&quot;:</b> <i>NUMBER</i><b>,</b>
<b>        &quot;used&quot;:</b> <i>NUMBER</i><b>,</b>
<b>        &quot;inv&quot;:</b> <i>BOOLEAN</i>
<b>}}</b></pre> <p>This object represents a named quota.</p>
<p><b>family</b></p>
<p>The table’s family.</p>
<p><b>table</b></p>
<p>The table’s name.</p>
<p><b>name</b></p>
<p>The quota’s name.</p>
<p><b>handle</b></p>
<p>The quota’s handle. In input, it is used by the <b>delete</b> command only.</p>
<p><b>bytes</b></p>
<p>Quota threshold.</p>
<p><b>used</b></p>
<p>Quota used so far.</p>
<p><b>inv</b></p>
<p>If true, match if the quota has been exceeded.</p> <h3>CT HELPER</h3> <pre><b>{ &quot;ct helper&quot;: {</b>
<b>        &quot;family&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;table&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;name&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;handle&quot;:</b> <i>... '</i><i></i><b>,</b>
<b>        &quot;type&quot;:</b><i> 'STRING</i><b>,</b>
<b>        &quot;protocol&quot;:</b> <i>CTH_PROTO</i><b>,</b>
<b>        &quot;l3proto&quot;:</b> <i>STRING</i>
<b>}}</b>
<i>CTH_PROTO</i> := <b>&quot;tcp&quot;</b> | <b>&quot;udp&quot;</b></pre> <p>This object represents a named conntrack helper.</p>
<p><b>family</b></p>
<p>The table’s family.</p>
<p><b>table</b></p>
<p>The table’s name.</p>
<p><b>name</b></p>
<p>The ct helper’s name.</p>
<p><b>handle</b></p>
<p>The ct helper’s handle. In input, it is used by the <b>delete</b> command only.</p>
<p><b>type</b></p>
<p>The ct helper type name, e.g. <b>&quot;ftp&quot;</b> or <b>&quot;tftp&quot;</b>.</p>
<p><b>protocol</b></p>
<p>The ct helper’s layer 4 protocol.</p>
<p><b>l3proto</b></p>
<p>The ct helper’s layer 3 protocol, e.g. <b>&quot;ip&quot;</b> or <b>&quot;ip6&quot;</b>.</p> <h3>LIMIT</h3> <pre><b>{ &quot;limit&quot;: {</b>
<b>        &quot;family&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;table&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;name&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;handle&quot;:</b> <i>NUMBER</i><b>,</b>
<b>        &quot;rate&quot;:</b> <i>NUMBER</i><b>,</b>
<b>        &quot;per&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;burst&quot;:</b> <i>NUMBER</i><b>,</b>
<b>        &quot;unit&quot;:</b> <i>LIMIT_UNIT</i><b>,</b>
<b>        &quot;inv&quot;:</b> <i>BOOLEAN</i>
<b>}}</b>
<i>LIMIT_UNIT</i> := <b>&quot;packets&quot;</b> | <b>&quot;bytes&quot;</b></pre> <p>This object represents a named limit.</p>
<p><b>family</b></p>
<p>The table’s family.</p>
<p><b>table</b></p>
<p>The table’s name.</p>
<p><b>name</b></p>
<p>The limit’s name.</p>
<p><b>handle</b></p>
<p>The limit’s handle. In input, it is used by the <b>delete</b> command only.</p>
<p><b>rate</b></p>
<p>The limit’s rate value.</p>
<p><b>per</b></p>
<p>Time unit to apply the limit to, e.g. <b>&quot;week&quot;</b>, <b>&quot;day&quot;</b>, <b>&quot;hour&quot;</b>, etc. If omitted, defaults to <b>&quot;second&quot;</b>.</p>
<p><b>burst</b></p>
<p>The limit’s burst value. If omitted, defaults to <b>0</b>.</p>
<p><b>unit</b></p>
<p>Unit of rate and burst values. If omitted, defaults to <b>&quot;packets&quot;</b>.</p>
<p><b>inv</b></p>
<p>If true, match if limit was exceeded. If omitted, defaults to <b>false</b>.</p> <h3>CT TIMEOUT</h3> <pre><b>{ &quot;ct timeout&quot;: {</b>
<b>        &quot;family&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;table&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;name&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;handle&quot;:</b> <i>NUMBER</i><b>,</b>
<b>        &quot;protocol&quot;:</b> <i>CTH_PROTO</i><b>,</b>
<b>        &quot;state&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;value:</b> <i>NUMBER</i><b>,</b>
<b>        &quot;l3proto&quot;:</b> <i>STRING</i>
<b>}}</b>
<i>CTH_PROTO</i> := <b>&quot;tcp&quot;</b> | <b>&quot;udp&quot;</b> | <b>&quot;dccp&quot;</b> | <b>&quot;sctp&quot;</b> | <b>&quot;gre&quot;</b> | <b>&quot;icmpv6&quot;</b> | <b>&quot;icmp&quot;</b> | <b>&quot;generic&quot;</b></pre> <p>This object represents a named conntrack timeout policy.</p>
<p><b>family</b></p>
<p>The table’s family.</p>
<p><b>table</b></p>
<p>The table’s name.</p>
<p><b>name</b></p>
<p>The ct timeout object’s name.</p>
<p><b>handle</b></p>
<p>The ct timeout object’s handle. In input, it is used by <b>delete</b> command only.</p>
<p><b>protocol</b></p>
<p>The ct timeout object’s layer 4 protocol.</p>
<p><b>state</b></p>
<p>The connection state name, e.g. <b>&quot;established&quot;</b>, <b>&quot;syn_sent&quot;</b>, <b>&quot;close&quot;</b> or <b>&quot;close_wait&quot;</b>, for which the timeout value has to be updated.</p>
<p><b>value</b></p>
<p>The updated timeout value for the specified connection state.</p>
<p><b>l3proto</b></p>
<p>The ct timeout object’s layer 3 protocol, e.g. <b>&quot;ip&quot;</b> or <b>&quot;ip6&quot;</b>.</p> <h3>CT EXPECTATION</h3> <pre><b>{ &quot;ct expectation&quot;: {</b>
<b>        &quot;family&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;table&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;name&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;handle&quot;:</b> <i>NUMBER</i><b>,</b>
<b>        &quot;l3proto&quot;:</b> <i>STRING</i>
        &quot;protocol&quot;:* <i>CTH_PROTO</i><b>,</b>
<b>        &quot;dport&quot;:</b> <i>NUMBER</i><b>,</b>
<b>        &quot;timeout:</b> <i>NUMBER</i><b>,</b>
<b>        &quot;size:</b> <i>NUMBER</i><b>,</b>
<b>*}}</b>
<i>CTH_PROTO</i> := <b>&quot;tcp&quot;</b> | <b>&quot;udp&quot;</b> | <b>&quot;dccp&quot;</b> | <b>&quot;sctp&quot;</b> | <b>&quot;gre&quot;</b> | <b>&quot;icmpv6&quot;</b> | <b>&quot;icmp&quot;</b> | <b>&quot;generic&quot;</b></pre> <p>This object represents a named conntrack expectation.</p>
<p><b>family</b></p>
<p>The table’s family.</p>
<p><b>table</b></p>
<p>The table’s name.</p>
<p><b>name</b></p>
<p>The ct expectation object’s name.</p>
<p><b>handle</b></p>
<p>The ct expectation object’s handle. In input, it is used by <b>delete</b> command only.</p>
<p><b>l3proto</b></p>
<p>The ct expectation object’s layer 3 protocol, e.g. <b>&quot;ip&quot;</b> or <b>&quot;ip6&quot;</b>.</p>
<p><b>protocol</b></p>
<p>The ct expectation object’s layer 4 protocol.</p>
<p><b>dport</b></p>
<p>The destination port of the expected connection.</p>
<p><b>timeout</b></p>
<p>The time in millisecond that this expectation will live.</p>
<p><b>size</b></p>
<p>The maximum count of expectations to be living in the same time.</p> <h2>STATEMENTS</h2>
<p>Statements are the building blocks for rules. Each rule consists of at least one.</p> <h3>VERDICT</h3> <pre><b>{ &quot;accept&quot;: null }</b>
<b>{ &quot;drop&quot;: null }</b>
<b>{ &quot;continue&quot;: null }</b>
<b>{ &quot;return&quot;: null }</b>
<b>{ &quot;jump&quot;: { &quot;target&quot;: * </b><b></b><i>STRING</i><b> *}}</b>
<b>{ &quot;goto&quot;: { &quot;target&quot;: * </b><b></b><i>STRING</i><b> *}}</b></pre> <p>A verdict either terminates packet traversal through the current chain or delegates to a different one.</p>
<p><b>jump</b> and <b>goto</b> statements expect a target chain name.</p> <h3>MATCH</h3> <pre><b>{ &quot;match&quot;: {</b>
<b>        &quot;left&quot;:</b> <i>EXPRESSION</i><b>,</b>
<b>        &quot;right&quot;:</b> <i>EXPRESSION</i><b>,</b>
<b>        &quot;op&quot;:</b> <i>STRING</i>
<b>}}</b></pre> <p>This matches the expression on left hand side (typically a packet header or packet meta info) with the expression on right hand side (typically a constant value). If the statement evaluates to true, the next statement in this rule is considered. If not, processing continues with the next rule in the same chain.</p>
<p><b>left</b></p>
<p>Left hand side of this match.</p>
<p><b>right</b></p>
<p>Right hand side of this match.</p>
<p><b>op</b></p>
<p>Operator indicating the type of comparison.</p>
<p><b>OPERATORS</b> <br/>
</p> <table> <tr> <td style="vertical-align: top;"><b>==</b></td> <td style="vertical-align: top;">Equal</td> </tr> <tr> <td style="vertical-align: top;"><b>!=</b></td> <td style="vertical-align: top;">Not equal</td> </tr> <tr> <td style="vertical-align: top;"><b>&lt;</b></td> <td style="vertical-align: top;">Less than</td> </tr> <tr> <td style="vertical-align: top;"><b>&gt;</b></td> <td style="vertical-align: top;">Greater than</td> </tr> <tr> <td style="vertical-align: top;"><b>⇐</b></td> <td style="vertical-align: top;">Less than or equal to</td> </tr> <tr> <td style="vertical-align: top;"><b>&gt;=</b></td> <td style="vertical-align: top;">Greater than or equal to</td> </tr> <tr> <td style="vertical-align: top;"><b>in</b></td> <td style="vertical-align: top;">Perform a lookup, i.e. test if bits on RHS are contained in LHS value</td> </tr>
</table>

<p>Unlike with the standard API, the operator is mandatory here. In the standard API, a missing operator may be resolved in two ways, depending on the type of expression on the RHS:</p>

<p>•If the RHS is a bitmask or a list of bitmasks, the expression resolves into a binary operation with the inequality operator, like this: <i>LHS &amp; RHS != 0</i>.</p>

<p>•In any other case, the equality operator is simply inserted.</p>
<p>For the non-trivial first case, the JSON API supports the <b>in</b> operator.</p> <h3>COUNTER</h3> <pre><b>{ &quot;counter&quot;: {</b>
<b>        &quot;packets&quot;:</b> <i>NUMBER</i><b>,</b>
<b>        &quot;bytes&quot;:</b> <i>NUMBER</i>
<b>}}</b>
<b>{ &quot;counter&quot;:</b> <i>STRING</i> <b>}</b></pre> <p>This object represents a byte/packet counter. In input, no properties are required. If given, they act as initial values for the counter.</p>
<p>The first form creates an anonymous counter which lives in the rule it appears in. The second form specifies a reference to a named counter object.</p>
<p><b>packets</b></p>
<p>Packets counted.</p>
<p><b>bytes</b></p>
<p>Bytes counted.</p> <h3>MANGLE</h3> <pre><b>{ &quot;mangle&quot;: {</b>
<b>        &quot;key&quot;:</b> <i>EXPRESSION</i><b>,</b>
<b>        &quot;value&quot;:</b> <i>EXPRESSION</i>
<b>}}</b></pre> <p>This changes the packet data or meta info.</p>
<p><b>key</b></p>
<p>The packet data to be changed, given as an <b>exthdr</b>, <b>payload</b>, <b>meta</b>, <b>ct</b> or <b>ct helper</b> expression.</p>
<p><b>value</b></p>
<p>Value to change data to.</p> <h3>QUOTA</h3> <pre><b>{ &quot;quota&quot;: {</b>
<b>        &quot;val&quot;:</b> <i>NUMBER</i><b>,</b>
<b>        &quot;val_unit&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;used&quot;:</b> <i>NUMBER</i><b>,</b>
<b>        &quot;used_unit&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;inv&quot;:</b> <i>BOOLEAN</i>
<b>}}</b>
<b>{ &quot;quota&quot;:</b> <i>STRING</i> <b>}</b></pre> <p>The first form creates an anonymous quota which lives in the rule it appears in. The second form specifies a reference to a named quota object.</p>
<p><b>val</b></p>
<p>Quota value.</p>
<p><b>val_unit</b></p>
<p>Unit of <b>val</b>, e.g. <b>&quot;kbytes&quot;</b> or <b>&quot;mbytes&quot;</b>. If omitted, defaults to <b>&quot;bytes&quot;</b>.</p>
<p><b>used</b></p>
<p>Quota used so far. Optional on input. If given, serves as initial value.</p>
<p><b>used_unit</b></p>
<p>Unit of <b>used</b>. Defaults to <b>&quot;bytes&quot;</b>.</p>
<p><b>inv</b></p>
<p>If <b>true</b>, will match if quota was exceeded. Defaults to <b>false</b>.</p> <h3>LIMIT</h3> <pre><b>{ &quot;limit&quot;: {</b>
<b>        &quot;rate&quot;:</b> <i>NUMBER</i><b>,</b>
<b>        &quot;rate_unit&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;per&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;burst&quot;:</b> <i>NUMBER</i><b>,</b>
<b>        &quot;burst_unit&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;inv&quot;:</b> <i>BOOLEAN</i>
<b>}}</b>
<b>{ &quot;limit&quot;:</b> <i>STRING</i> <b>}</b></pre> <p>The first form creates an anonymous limit which lives in the rule it appears in. The second form specifies a reference to a named limit object.</p>
<p><b>rate</b></p>
<p>Rate value to limit to.</p>
<p><b>rate_unit</b></p>
<p>Unit of <b>rate</b>, e.g. <b>&quot;packets&quot;</b> or <b>&quot;mbytes&quot;</b>. Defaults to <b>&quot;packets&quot;</b>.</p>
<p><b>per</b></p>
<p>Denominator of <b>rate</b>, e.g. <b>&quot;week&quot;</b> or <b>&quot;minutes&quot;</b>.</p>
<p><b>burst</b></p>
<p>Burst value. Defaults to <b>0</b>.</p>
<p><b>burst_unit</b></p>
<p>Unit of <b>burst</b>, ignored if <b>rate_unit</b> is <b>&quot;packets&quot;</b>. Defaults to <b>&quot;bytes&quot;</b>.</p>
<p><b>inv</b></p>
<p>If <b>true</b>, matches if the limit was exceeded. Defaults to <b>false</b>.</p> <h3>FWD</h3> <pre><b>{ &quot;fwd&quot;: {</b>
<b>        &quot;dev&quot;:</b> <i>EXPRESSION</i><b>,</b>
<b>        &quot;family&quot;:</b> <i>FWD_FAMILY</i><b>,</b>
<b>        &quot;addr&quot;:</b> <i>EXPRESSION</i>
<b>}}</b>
<i>FWD_FAMILY</i> := <b>&quot;ip&quot;</b> | <b>&quot;ip6&quot;</b></pre> <p>Forward a packet to a different destination.</p>
<p><b>dev</b></p>
<p>Interface to forward the packet on.</p>
<p><b>family</b></p>
<p>Family of <b>addr</b>.</p>
<p><b>addr</b></p>
<p>IP(v6) address to forward the packet to.</p>
<p>Both <b>family</b> and <b>addr</b> are optional, but if at least one is given, both must be present.</p> <h3>NOTRACK</h3> <pre><b>{ &quot;notrack&quot;: null }</b></pre> <p>Disable connection tracking for the packet.</p> <h3>DUP</h3> <pre><b>{ &quot;dup&quot;: {</b>
<b>        &quot;addr&quot;:</b> <i>EXPRESSION</i><b>,</b>
<b>        &quot;dev&quot;:</b> <i>EXPRESSION</i>
<b>}}</b></pre> <p>Duplicate a packet to a different destination.</p>
<p><b>addr</b></p>
<p>Address to duplicate packet to.</p>
<p><b>dev</b></p>
<p>Interface to duplicate packet on. May be omitted to not specify an interface explicitly.</p> <h3>NETWORK ADDRESS TRANSLATION</h3> <pre><b>{ &quot;snat&quot;: {</b>
<b>        &quot;addr&quot;:</b> <i>EXPRESSION</i><b>,</b>
<b>        &quot;family&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;port&quot;:</b> <i>EXPRESSION</i><b>,</b>
<b>        &quot;flags&quot;:</b> <i>FLAGS</i>
<b>}}</b>
<b>{ &quot;dnat&quot;: {</b>
<b>        &quot;addr&quot;:</b> <i>EXPRESSION</i><b>,</b>
<b>        &quot;family&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;port&quot;:</b> <i>EXPRESSION</i><b>,</b>
<b>        &quot;flags&quot;:</b> <i>FLAGS</i>
<b>}}</b>
<b>{ &quot;masquerade&quot;: {</b>
<b>        &quot;port&quot;:</b> <i>EXPRESSION</i><b>,</b>
<b>        &quot;flags&quot;:</b> <i>FLAGS</i>
<b>}}</b>
<b>{ &quot;redirect&quot;: {</b>
<b>        &quot;port&quot;:</b> <i>EXPRESSION</i><b>,</b>
<b>        &quot;flags&quot;:</b> <i>FLAGS</i>
<b>}}</b>
<i>FLAGS</i> := <i>FLAG</i> | <b>[</b> <i>FLAG_LIST</i> <b>]</b>
<i>FLAG_LIST</i> := <i>FLAG</i> [<b>,</b> <i>FLAG_LIST</i> ]
<i>FLAG</i> := <b>&quot;random&quot;</b> | <b>&quot;fully-random&quot;</b> | <b>&quot;persistent&quot;</b></pre> <p>Perform Network Address Translation.</p>
<p><b>addr</b></p>
<p>Address to translate to.</p>
<p><b>family</b></p>
<p>Family of <b>addr</b>, either <b>ip</b> or <b>ip6</b>. Required in <b>inet</b> table family.</p>
<p><b>port</b></p>
<p>Port to translate to.</p>
<p><b>flags</b></p>
<p>Flag(s).</p>
<p>All properties are optional and default to none.</p> <h3>REJECT</h3> <pre><b>{ &quot;reject&quot;: {</b>
<b>        &quot;type&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;expr&quot;:</b> <i>EXPRESSION</i>
<b>}}</b></pre> <p>Reject the packet and send the given error reply.</p>
<p><b>type</b></p>
<p>Type of reject, either <b>&quot;tcp reset&quot;</b>, <b>&quot;icmpx&quot;</b>, <b>&quot;icmp&quot;</b> or <b>&quot;icmpv6&quot;</b>.</p>
<p><b>expr</b></p>
<p>ICMP code to reject with.</p>
<p>All properties are optional.</p> <h3>SET</h3> <pre><b>{ &quot;set&quot;: {</b>
<b>        &quot;op&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;elem&quot;:</b> <i>EXPRESSION</i><b>,</b>
<b>        &quot;set&quot;:</b> <i>STRING</i>
<b>}}</b></pre> <p>Dynamically add/update elements to a set.</p>
<p><b>op</b></p>
<p>Operator on set, either <b>&quot;add&quot;</b> or <b>&quot;update&quot;</b>.</p>
<p><b>elem</b></p>
<p>Set element to add or update.</p>
<p><b>set</b></p>
<p>Set reference.</p> <h3>LOG</h3> <pre><b>{ &quot;log&quot;: {</b>
<b>        &quot;prefix&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;group&quot;:</b> <i>NUMBER</i><b>,</b>
<b>        &quot;snaplen&quot;:</b> <i>NUMBER</i><b>,</b>
<b>        &quot;queue-threshold&quot;:</b> <i>NUMBER</i><b>,</b>
<b>        &quot;level&quot;:</b> <i>LEVEL</i><b>,</b>
<b>        &quot;flags&quot;:</b> <i>FLAGS</i>
<b>}}</b>
<i>LEVEL</i> := <b>&quot;emerg&quot;</b> | <b>&quot;alert&quot;</b> | <b>&quot;crit&quot;</b> | <b>&quot;err&quot;</b> | <b>&quot;warn&quot;</b> | <b>&quot;notice&quot;</b> |
           <b>&quot;info&quot;</b> | <b>&quot;debug&quot;</b> | <b>&quot;audit&quot;</b>
<i>FLAGS</i> := <i>FLAG</i> | <b>[</b> <i>FLAG_LIST</i> <b>]</b>
<i>FLAG_LIST</i> := <i>FLAG</i> [<b>,</b> <i>FLAG_LIST</i> ]
<i>FLAG</i> := <b>&quot;tcp sequence&quot;</b> | <b>&quot;tcp options&quot;</b> | <b>&quot;ip options&quot;</b> | <b>&quot;skuid&quot;</b> |
          <b>&quot;ether&quot;</b> | <b>&quot;all&quot;</b></pre> <p>Log the packet.</p>
<p><b>prefix</b></p>
<p>Prefix for log entries.</p>
<p><b>group</b></p>
<p>Log group.</p>
<p><b>snaplen</b></p>
<p>Snaplen for logging.</p>
<p><b>queue-threshold</b></p>
<p>Queue threshold.</p>
<p><b>level</b></p>
<p>Log level. Defaults to <b>&quot;warn&quot;</b>.</p>
<p><b>flags</b></p>
<p>Log flags.</p>
<p>All properties are optional.</p> <h3>CT HELPER</h3> <pre><b>{ &quot;ct helper&quot;:</b> <i>EXPRESSION</i> <b>}</b></pre> <p>Enable the specified conntrack helper for this packet.</p>
<p><b>ct helper</b></p>
<p>CT helper reference.</p> <h3>METER</h3> <pre><b>{ &quot;meter&quot;: {</b>
<b>        &quot;name&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;key&quot;:</b> <i>EXPRESSION</i><b>,</b>
<b>        &quot;stmt&quot;:</b> <i>STATEMENT</i>
<b>}}</b></pre> <p>Apply a given statement using a meter.</p>
<p><b>name</b></p>
<p>Meter name.</p>
<p><b>key</b></p>
<p>Meter key.</p>
<p><b>stmt</b></p>
<p>Meter statement.</p> <h3>QUEUE</h3> <pre><b>{ &quot;queue&quot;: {</b>
<b>        &quot;num&quot;:</b> <i>EXPRESSION</i><b>,</b>
<b>        &quot;flags&quot;:</b> <i>FLAGS</i>
<b>}}</b>
<i>FLAGS</i> := <i>FLAG</i> | <b>[</b> <i>FLAG_LIST</i> <b>]</b>
<i>FLAG_LIST</i> := <i>FLAG</i> [<b>,</b> <i>FLAG_LIST</i> ]
<i>FLAG</i> := <b>&quot;bypass&quot;</b> | <b>&quot;fanout&quot;</b></pre> <p>Queue the packet to userspace.</p>
<p><b>num</b></p>
<p>Queue number.</p>
<p><b>flags</b></p>
<p>Queue flags.</p> <h3>VERDICT MAP</h3> <pre><b>{ &quot;vmap&quot;: {</b>
<b>        &quot;key&quot;:</b> <i>EXPRESSION</i><b>,</b>
<b>        &quot;data&quot;:</b> <i>EXPRESSION</i>
<b>}}</b></pre> <p>Apply a verdict conditionally.</p>
<p><b>key</b></p>
<p>Map key.</p>
<p><b>data</b></p>
<p>Mapping expression consisting of value/verdict pairs.</p> <h3>CT COUNT</h3> <pre><b>{ &quot;ct count&quot;: {</b>
<b>        &quot;val&quot;:</b> <i>NUMBER</i><b>,</b>
<b>        &quot;inv&quot;:</b> <i>BOOLEAN</i>
<b>}}</b></pre> <p>Limit the number of connections using conntrack.</p>
<p><b>val</b></p>
<p>Connection count threshold.</p>
<p><b>inv</b></p>
<p>If <b>true</b>, match if <b>val</b> was exceeded. If omitted, defaults to <b>false</b>.</p> <h3>CT TIMEOUT</h3> <pre><b>{ &quot;ct timeout&quot;:</b> <i>EXPRESSION</i> <b>}</b></pre> <p>Assign connection tracking timeout policy.</p>
<p><b>ct timeout</b></p>
<p>CT timeout reference.</p> <h3>CT EXPECTATION</h3> <pre><b>{ &quot;ct expectation&quot;:</b> <i>EXPRESSION</i> <b>}</b></pre> <p>Assign connection tracking expectation.</p>
<p><b>ct expectation</b></p>
<p>CT expectation reference.</p> <h3>XT</h3> <pre><b>{ &quot;xt&quot;: {</b>
<b>        &quot;type&quot;:</b> <i>TYPENAME</i><b>,</b>
<b>        &quot;name&quot;:</b> <i>STRING</i>
<b>}}</b>
<i>TYPENAME</i> := <b>match</b> | <b>target</b> | <b>watcher</b></pre> <p>This represents an xt statement from xtables compat interface. It is a fallback if translation is not available or not complete.</p>
<p>Seeing this means the ruleset (or parts of it) were created by <b>iptables-nft</b> and one should use that to manage it.</p>
<p><b>BEWARE:</b> nftables won’t restore these statements.</p> <h2>EXPRESSIONS</h2>
<p>Expressions are the building blocks of (most) statements. In their most basic form, they are just immediate values represented as a JSON string, integer or boolean type.</p> <h3>IMMEDIATES</h3> <pre><i>STRING</i>
<i>NUMBER</i>
<i>BOOLEAN</i></pre> <p>Immediate expressions are typically used for constant values. For strings, there are two special cases:</p>
<p><b>@STRING</b></p>
<p>The remaining part is taken as set name to create a set reference.</p>
<p><b>\</b>*</p>
<p>Construct a wildcard expression.</p> <h3>LISTS</h3> <pre><i>ARRAY</i></pre> <p>List expressions are constructed by plain arrays containing of an arbitrary number of expressions.</p> <h3>CONCAT</h3> <pre><b>{ &quot;concat&quot;:</b> <i>CONCAT</i> <b>}</b>
<i>CONCAT</i> := <b>[</b> <i>EXPRESSION_LIST</i> <b>]</b>
<i>EXPRESSION_LIST</i> := <i>EXPRESSION</i> [<b>,</b> <i>EXPRESSION_LIST</i> ]</pre> <p>Concatenate several expressions.</p> <h3>SET</h3> <pre><b>{ &quot;set&quot;:</b> <i>SET</i> <b>}</b>
<i>SET</i> := <i>EXPRESSION</i> | <b>[</b> <i>EXPRESSION_LIST</i> <b>]</b></pre> <p>This object constructs an anonymous set. For mappings, an array of arrays with exactly two elements is expected.</p> <h3>MAP</h3> <pre><b>{ &quot;map&quot;: {</b>
<b>        &quot;key&quot;:</b> <i>EXPRESSION</i><b>,</b>
<b>        &quot;data&quot;:</b> <i>EXPRESSION</i>
<b>}}</b></pre> <p>Map a key to a value.</p>
<p><b>key</b></p>
<p>Map key.</p>
<p><b>data</b></p>
<p>Mapping expression consisting of value/target pairs.</p> <h3>PREFIX</h3> <pre><b>{ &quot;prefix&quot;: {</b>
<b>        &quot;addr&quot;:</b> <i>EXPRESSION</i><b>,</b>
<b>        &quot;len&quot;:</b> <i>NUMBER</i>
<b>}}</b></pre> <p>Construct an IPv4 or IPv6 prefix consisting of address part in <b>addr</b> and prefix length in <b>len</b>.</p> <h3>RANGE</h3> <pre><b>{ &quot;range&quot;: [</b> <i>EXPRESSION</i> <b>,</b> <i>EXPRESSION</i> <b>] }</b></pre> <p>Construct a range of values. The first array item denotes the lower boundary, the second one the upper boundary.</p> <h3>PAYLOAD</h3> <pre><b>{ &quot;payload&quot;: {</b>
<b>        &quot;base&quot;:</b> <i>BASE</i><b>,</b>
<b>        &quot;offset&quot;:</b> <i>NUMBER</i><b>,</b>
<b>        &quot;len&quot;:</b> <i>NUMBER</i>
<b>}}</b>
<b>{ &quot;payload&quot;: {</b>
<b>        &quot;protocol&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;field&quot;:</b> <i>STRING</i>
<b>}}</b>
<i>BASE</i> := <b>&quot;ll&quot;</b> | <b>&quot;nh&quot;</b> | <b>&quot;th&quot;</b></pre> <p>Construct a payload expression, i.e. a reference to a certain part of packet data. The first form creates a raw payload expression to point at a random number (<b>len</b>) of bits at a certain offset (<b>offset</b>) from a given reference point (<b>base</b>). The following <b>base</b> values are accepted:</p>
<p><b>&quot;ll&quot;</b></p>
<p>The offset is relative to Link Layer header start offset.</p>
<p><b>&quot;nh&quot;</b></p>
<p>The offset is relative to Network Layer header start offset.</p>
<p><b>&quot;th&quot;</b></p>
<p>The offset is relative to Transport Layer header start offset.</p>
<p>The second form allows one to reference a field by name (<b>field</b>) in a named packet header (<b>protocol</b>).</p> <h3>EXTHDR</h3> <pre><b>{ &quot;exthdr&quot;: {</b>
<b>        &quot;name&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;field&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;offset&quot;:</b> <i>NUMBER</i>
<b>}}</b></pre> <p>Create a reference to a field (<b>field</b>) in an IPv6 extension header (<b>name</b>). <b>offset</b> is used only for <b>rt0</b> protocol.</p>
<p>If the <b>field</b> property is not given, the expression is to be used as a header existence check in a <b>match</b> statement with a boolean on the right hand side.</p> <h3>TCP OPTION</h3> <pre><b>{ &quot;tcp option&quot;: {</b>
<b>        &quot;name&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;field&quot;:</b> <i>STRING</i>
<b>}}</b></pre> <p>Create a reference to a field (<b>field</b>) of a TCP option header (<b>name</b>).</p>
<p>If the <b>field</b> property is not given, the expression is to be used as a TCP option existence check in a <b>match</b> statement with a boolean on the right hand side.</p> <h3>SCTP CHUNK</h3> <pre><b>{ &quot;sctp chunk&quot;: {</b>
<b>        &quot;name&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;field&quot;:</b> <i>STRING</i>
<b>}}</b></pre> <p>Create a reference to a field (<b>field</b>) of an SCTP chunk (<b>name</b>).</p>
<p>If the <b>field</b> property is not given, the expression is to be used as an SCTP chunk existence check in a <b>match</b> statement with a boolean on the right hand side.</p> <h3>DCCP OPTION</h3> <pre><b>{ &quot;dccp option&quot;: {</b>
<b>        &quot;type&quot;:</b> <i>NUMBER</i>*
<b>}}</b></pre> <p>Create a reference to a DCCP option (<b>type</b>).</p>
<p>The expression is to be used as a DCCP option existence check in a <b>match</b> statement with a boolean on the right hand side.</p> <h3>META</h3> <pre><b>{ &quot;meta&quot;: {</b>
<b>        &quot;key&quot;:</b> <i>META_KEY</i>
<b>}}</b>
<i>META_KEY</i> := <b>&quot;length&quot;</b> | <b>&quot;protocol&quot;</b> | <b>&quot;priority&quot;</b> | <b>&quot;random&quot;</b> | <b>&quot;mark&quot;</b> |
              <b>&quot;iif&quot;</b> | <b>&quot;iifname&quot;</b> | <b>&quot;iiftype&quot;</b> | <b>&quot;oif&quot;</b> | <b>&quot;oifname&quot;</b> |
              <b>&quot;oiftype&quot;</b> | <b>&quot;skuid&quot;</b> | <b>&quot;skgid&quot;</b> | <b>&quot;nftrace&quot;</b> |
              <b>&quot;rtclassid&quot;</b> | <b>&quot;ibriport&quot;</b> | <b>&quot;obriport&quot;</b> | <b>&quot;ibridgename&quot;</b> |
              <b>&quot;obridgename&quot;</b> | <b>&quot;pkttype&quot;</b> | <b>&quot;cpu&quot;</b> | <b>&quot;iifgroup&quot;</b> |
              <b>&quot;oifgroup&quot;</b> | <b>&quot;cgroup&quot;</b> | <b>&quot;nfproto&quot;</b> | <b>&quot;l4proto&quot;</b> |
              <b>&quot;secpath&quot;</b></pre> <p>Create a reference to packet meta data.</p> <h3>RT</h3> <pre><b>{ &quot;rt&quot;: {</b>
<b>        &quot;key&quot;:</b> <i>RT_KEY</i><b>,</b>
<b>        &quot;family&quot;:</b> <i>RT_FAMILY</i>
<b>}}</b>
<i>RT_KEY</i> := <b>&quot;classid&quot;</b> | <b>&quot;nexthop&quot;</b> | <b>&quot;mtu&quot;</b>
<i>RT_FAMILY</i> := <b>&quot;ip&quot;</b> | <b>&quot;ip6&quot;</b></pre> <p>Create a reference to packet routing data.</p>
<p>The <b>family</b> property is optional and defaults to unspecified.</p> <h3>CT</h3> <pre><b>{ &quot;ct&quot;: {</b>
<b>        &quot;key&quot;:</b> <i>STRING</i><b>,</b>
<b>        &quot;family&quot;:</b> <i>CT_FAMILY</i><b>,</b>
<b>        &quot;dir&quot;:</b> <i>CT_DIRECTION</i>
<b>}}</b>
<i>CT_FAMILY</i> := <b>&quot;ip&quot;</b> | <b>&quot;ip6&quot;</b>
<i>CT_DIRECTION</i> := <b>&quot;original&quot;</b> | <b>&quot;reply&quot;</b></pre> <p>Create a reference to packet conntrack data.</p>
<p>Some CT keys do not support a direction. In this case, <b>dir</b> must not be given.</p> <h3>NUMGEN</h3> <pre><b>{ &quot;numgen&quot;: {</b>
<b>        &quot;mode&quot;:</b> <i>NG_MODE</i><b>,</b>
<b>        &quot;mod&quot;:</b> <i>NUMBER</i><b>,</b>
<b>        &quot;offset&quot;:</b> <i>NUMBER</i>
<b>}}</b>
<i>NG_MODE</i> := <b>&quot;inc&quot;</b> | <b>&quot;random&quot;</b></pre> <p>Create a number generator.</p>
<p>The <b>offset</b> property is optional and defaults to 0.</p> <h3>HASH</h3> <pre><b>{ &quot;jhash&quot;: {</b>
<b>        &quot;mod&quot;:</b> <i>NUMBER</i><b>,</b>
<b>        &quot;offset&quot;:</b> <i>NUMBER</i><b>,</b>
<b>        &quot;expr&quot;:</b> <i>EXPRESSION</i><b>,</b>
<b>        &quot;seed&quot;:</b> <i>NUMBER</i>
<b>}}</b>
<b>{ &quot;symhash&quot;: {</b>
<b>        &quot;mod&quot;:</b> <i>NUMBER</i><b>,</b>
<b>        &quot;offset&quot;:</b> <i>NUMBER</i>
<b>}}</b></pre> <p>Hash packet data.</p>
<p>The <b>offset</b> and <b>seed</b> properties are optional and default to 0.</p> <h3>FIB</h3> <pre><b>{ &quot;fib&quot;: {</b>
<b>        &quot;result&quot;:</b> <i>FIB_RESULT</i><b>,</b>
<b>        &quot;flags&quot;:</b> <i>FIB_FLAGS</i>
<b>}}</b>
<i>FIB_RESULT</i> := <b>&quot;oif&quot;</b> | <b>&quot;oifname&quot;</b> | <b>&quot;type&quot;</b>
<i>FIB_FLAGS</i> := <i>FIB_FLAG</i> | <b>[</b> <i>FIB_FLAG_LIST</i> <b>]</b>
<i>FIB_FLAG_LIST</i> := <i>FIB_FLAG</i> [<b>,</b> <i>FIB_FLAG_LIST</i> ]
<i>FIB_FLAG</i> := <b>&quot;saddr&quot;</b> | <b>&quot;daddr&quot;</b> | <b>&quot;mark&quot;</b> | <b>&quot;iif&quot;</b> | <b>&quot;oif&quot;</b></pre> <p>Perform kernel Forwarding Information Base lookups.</p> <h3>BINARY OPERATION</h3> <pre><b>{ &quot;|&quot;: [</b> <i>EXPRESSION</i><b>,</b> <i>EXPRESSIONS</i> <b>] }</b>
<b>{ &quot;^&quot;: [</b> <i>EXPRESSION</i><b>,</b> <i>EXPRESSIONS</i> <b>] }</b>
<b>{ &quot;&amp;&quot;: [</b> <i>EXPRESSION</i><b>,</b> <i>EXPRESSIONS</i> <b>] }</b>
<b>{ &quot;</b><b>&lt;&lt;</b><b>&quot;: [</b> <i>EXPRESSION</i><b>,</b> <i>EXPRESSIONS</i> <b>] }</b>
<b>{ &quot;&gt;&gt;&quot;: [</b> <i>EXPRESSION</i><b>,</b> <i>EXPRESSIONS</i> <b>] }</b>
<i>EXPRESSIONS</i> := <i>EXPRESSION</i> | <i>EXPRESSION</i><b>,</b> <i>EXPRESSIONS</i></pre> <p>All binary operations expect an array of at least two expressions, of which the first element denotes the left hand side and the second one the right hand side. Extra elements are accepted in the given array and appended to the term accordingly.</p> <h3>VERDICT</h3> <pre><b>{ &quot;accept&quot;: null }</b>
<b>{ &quot;drop&quot;: null }</b>
<b>{ &quot;continue&quot;: null }</b>
<b>{ &quot;return&quot;: null }</b>
<b>{ &quot;jump&quot;: { &quot;target&quot;:</b> <i>STRING</i> <b>}}</b>
<b>{ &quot;goto&quot;: { &quot;target&quot;:</b> <i>STRING</i> <b>}}</b></pre> <p>Same as the <b>verdict</b> statement, but for use in verdict maps.</p>
<p><b>jump</b> and <b>goto</b> verdicts expect a target chain name.</p> <h3>ELEM</h3> <pre><b>{ &quot;elem&quot;: {</b>
<b>        &quot;val&quot;:</b> <i>EXPRESSION</i><b>,</b>
<b>        &quot;timeout&quot;:</b> <i>NUMBER</i><b>,</b>
<b>        &quot;expires&quot;:</b> <i>NUMBER</i><b>,</b>
<b>        &quot;comment&quot;:</b> <i>STRING</i>
<b>}}</b></pre> <p>Explicitly set element object, in case <b>timeout</b>, <b>expires</b> or <b>comment</b> are desired. Otherwise, it may be replaced by the value of <b>val</b>.</p> <h3>SOCKET</h3> <pre><b>{ &quot;socket&quot;: {</b>
<b>        &quot;key&quot;:</b> <i>SOCKET_KEY</i>
<b>}}</b>
<i>SOCKET_KEY</i> := <b>&quot;transparent&quot;</b></pre> <p>Construct a reference to packet’s socket.</p> <h3>OSF</h3> <pre><b>{ &quot;osf&quot;: {</b>
<b>        &quot;key&quot;:</b> <i>OSF_KEY</i><b>,</b>
<b>        &quot;ttl&quot;:</b> <i>OSF_TTL</i>
<b>}}</b>
<i>OSF_KEY</i> := <b>&quot;name&quot;</b>
<i>OSF_TTL</i> := <b>&quot;loose&quot;</b> | <b>&quot;skip&quot;</b></pre> <p>Perform OS fingerprinting. This expression is typically used in the LHS of a <b>match</b> statement.</p>
<p><b>key</b></p>
<p>Which part of the fingerprint info to match against. At this point, only the OS name is supported.</p>
<p><b>ttl</b></p>
<p>Define how the packet’s TTL value is to be matched. This property is optional. If omitted, the TTL value has to match exactly. A value of <b>loose</b> accepts TTL values less than the fingerprint one. A value of <b>skip</b> omits TTL value comparison entirely.</p> <h2>AUTHOR</h2>
<p><b>Phil Sutter</b> &lt;phil@nwl.cc&gt;</p>
<p>Author.</p>
