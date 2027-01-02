---
title: "python-blackboxprotobuf(3)"
name: "python-blackboxprotobuf"
section: "3"
letter: "p"
url: "/docs/linux/man/3-python-blackboxprotobuf/"
description: "blackboxprotobuf – decode and re-encode Protocol Buffer messages without a .proto descriptor"
---

<p>blackboxprotobuf – decode and re-encode Protocol Buffer messages without a .proto descriptor</p>
 <h2>SYNOPSIS</h2>
<pre><code>import blackboxprotobuf
message, typedef = blackboxprotobuf.decode_message(data)
data = blackboxprotobuf.encode_message(message, typedef)</code></pre><h2>DESCRIPTION</h2>
<p>The blackboxprotobuf library is a Python module for decoding and re-encoding Protocol Buffer (protobuf) messages without access to the original .proto descriptor file.</p>
<p>It is intended for reverse engineering and penetration testing scenarios where protobuf definitions are notavailable but messages must be inspected or modified.</p>
<p>The library provides both a programmatic Python interface and a command-line interface (see bbpb(1)).</p>
 <h2>BACKGROUND</h2>
<p>Protocol Buffers are a binary serialization format developed by Google. Messages are defined in .proto files shared between sender and receiver.</p>
<p>Serialized protobuf messages do not contain field names or complete type information. Each field contains:</p>
<p> <br/> * A field number <br/> * A wire type</p>
<p>The wire type defines how the field length is interpreted so that it allows unknown fields to be skipped.</p>
<p>The protoc compiler provides a --decode_raw option for decoding protocol buffers without the definition, but does not support reconstructing and re-encoding modified payloads. blackboxprotobuf fills this gap.</p>
 <h2>HOW IT WORKS</h2>
<p>The library performs best-effort type inference based on:</p>
<p> <br/> * The wire type <br/> * Field content</p>
<p>It constructs a type definition (&quot;typedef&quot;) that can later be used to re-encode the message.</p>
<p>Users may override the guessed types with custom type definitions and assign human-readable field names.</p>
 <h2>CORE API</h2>
<dl> 
<dt><b>decode_message(data, typedef=None, config=None)</b></dt> 
<dd>Decodes a protobuf byte string. <p>Returns a tuple: <br/> (message_dict, generated_typedef)</p> <p>If no typedef is provided, all field types are guessed.</p>  </dd> 
<dt><b>encode_message(message_dict, typedef, config=None)</b></dt> 
<dd>Encodes a message dictionary using the provided type definition. <p>All fields must be defined in the typedef.</p>  </dd> 
<dt><b>protobuf_to_json(data, typedef=None, config=None)</b></dt> 
<dd>Convenience wrapper for decoding to JSON-compatible structures.  </dd> 
<dt><b>protobuf_from_json(json_obj, typedef=None, config=None)</b></dt> 
<dd>Encode from JSON-compatible representation.  </dd>
</dl> <h2>TYPE DEFINITIONS</h2>
<p>Type definitions are Python dictionaries describing message structure.</p>
<p>Each entry:</p>
<p> <br/> key = field number (integer) <br/> value = dictionary containing at minimum:</p>
<p> <br/> &quot;type&quot; : string type identifier</p>
<p>Valid type identifiers are defined in: blackboxprotobuf.lib.types.type_maps</p>
<p>Message fields must also contain one of:</p>
<p> <br/> &quot;message_typedef&quot; <br/> &quot;message_type_name&quot;</p>
<p>If both are provided, message_type_name is ignored.</p>
 <h2>JSON CONVENIENCE FUNCTIONS</h2>
<p>The JSON helpers protobuf_to_json and protobuf_from_json automatically:</p>
<p> <br/> * Sort output fields <br/> * Improve readability of bytes <br/> * Annotate example values in typedef</p>
<p>These functions are designed for user-facing workflows.</p>
 <h2>PROTOFILE IMPORT/EXPORT</h2>
<dl> 
<dt><b>import_protofile(filename)</b></dt> 
<dd>Convert a .proto file into a blackboxprotobuf type definition.  </dd> 
<dt><b>export_protofile(typedef, filename)</b></dt> 
<dd>Export a type definition to a .proto file. <p>Limitations:</p> <p> <br/> * Not a complete protobuf parser <br/> * Does not automatically resolve import statements <br/> * Imported files must be manually processed first</p>  </dd>
</dl> <h2>TYPE VALIDATION</h2>
<dl> 
<dt><b>validate_typedef(typedef, previous_typedef=None)</b></dt> 
<dd>Validate internal consistency of a modified type definition. <p>It detects incompatible type changes, duplicate field names and structural inconsistencies.</p>  </dd>
</dl> <h2>HELPER FUNCTIONS</h2>
<dl> 
<dt><b>json_safe_transform()</b></dt> 
<dd>Encodes/decodes bytes using latin1 for readable JSON output.  </dd> 
<dt><b>sort_output()</b></dt> 
<dd>Sort decoded message fields numerically.  </dd> 
<dt><b>sort_typedef()</b></dt> 
<dd>Sort typedef fields for improved readability.  </dd>
</dl> <h2>CONFIGURATION</h2>
<p>Most API functions accept a config parameter of type:</p>
<p> <br/> blackboxprotobuf.lib.config.Config</p>
<p>This replaces earlier global variables.</p>
<p>Config options include:</p>

<dl> 
<dt><b>known_types</b></dt> 
<dd>Mapping of message type names to typedefs.  </dd> 
<dt><b>default_binary_type</b></dt> 
<dd>Default type for unknown binary fields. Default: &quot;bytes&quot; Alternatives: &quot;bytes_hex&quot;, future &quot;bytes_base64&quot;  </dd> 
<dt><b>default_types</b></dt> 
<dd>Override default wire-type mappings. Example: <br/> default_types[WIRETYPE_VARINT] = &quot;uint&quot; <p>If no config is provided, the global default configuration object is used.</p>  </dd>
</dl> <h2>WIRE TYPE BREAKDOWN</h2> <h3>Variable Length Integers (varint)</h3>
<p>Used for: <br/> * Integers <br/> * Booleans <br/> * Enums</p>
<p>Supported interpretations:</p>
<p> <br/> uint - unsigned <br/> int - signed (inefficient for negatives) <br/> sint - ZigZag encoding (efficient negatives)</p>
<p>Default: int</p>
 <h3>Fixed32 / Fixed64</h3>
<p>Fixed-size integers or floating point values. Default interpretation: floating point.</p>
 <h3>Length Delimited</h3>
<p>Used for:</p>
<p> <br/> * Strings <br/> * Bytes <br/> * Nested messages <br/> * Packed repeated fields</p>
<p>Default for unknown binary fields: string/bytes.</p>
<p>Packed repeated fields are difficult to distinguish from arbitrary byte strings and may require manual correction.</p>
 <h2>PACKED REPEATED FIELDS</h2>
<p>In protobuf v2, repeated fields had to be explicitly declared packed. In protobuf v3, they are packed by default.</p>
<p>Because packed fields omit per-element tags, correct parsing often requires user intervention.</p>
 <h2>EXAMPLE</h2>
<pre>import blackboxprotobuf
import base64
data = base64.b64decode('KglNb2RpZnkgTWU=')
message, typedef = blackboxprotobuf.decode_message(data)
message[5] = &quot;Modified Me&quot;
new_data = blackboxprotobuf.encode_message(message, typedef)</pre>
 <h2>SEE ALSO</h2>
<p>bbpb(1)</p>
 <h2>LICENSE</h2>
<p>Expat</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2018-2026 NCC Group Plc</p>
 <h2>MAN PAGE</h2>
<p>Enkelena Haxhija (EnkelenaH) created this man page based on the upstream README</p>
