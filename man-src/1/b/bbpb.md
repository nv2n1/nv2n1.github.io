---
title: "bbpb(1)"
name: "bbpb"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bbpb/"
description: "bbpb – decode and encode Protocol Buffer messages without a .proto definition"
---

<p>bbpb – decode and encode Protocol Buffer messages without a .proto definition</p>
 <h2>SYNOPSIS</h2>
<p>bbpb [OPTIONS]</p><p>python3 -m blackboxprotobuf [OPTIONS]</p><h2>DESCRIPTION</h2>
<p><b>bbpb</b> is the command line interface for the Blackbox protobuf library.</p>
<p>It allows decoding and re-encoding of Protocol Buffer (protobuf) messages without requiring access to the original .proto descriptor file.</p>
<p>The tool is intended for reverse engineering and security testing scenarios where protobuf definitions are not available but messages must be inspected or modified.</p>
<p>By default, input is read from standard input and output is written to standard output.</p>
 <h2>INVOCATION</h2>
<p>The CLI can be invoked as:</p>
<p> <br/> bbpb</p>
<p>or:</p>
<p> <br/> python3 -m blackboxprotobuf</p>
 <h2>MODES</h2>
<p>The CLI operates in two primary modes:</p>
<p> <br/> * Decoding (default) <br/> * Encoding (--encode)</p>
 <h2>DECODING</h2>
<p>In decoding mode, bbpb reads a protobuf binary payload from stdin and outputs a JSON representation.</p>
<p>By default, output is a JSON object containing:</p>
<p> <br/> message - decoded message <br/> typedef - generated type definition</p>

<dl> 
<dt><b>-r, --raw-decode</b></dt> 
<dd>Output only the decoded JSON message, without the type definition.  </dd> 
<dt><b>-it, --input-type <i>FILE</i></b></dt> 
<dd>Read a type definition from FILE instead of inferring all types.  </dd> 
<dt><b>-ot, --output-type <i>FILE</i></b></dt> 
<dd>Write the generated type definition to FILE.  </dd> 
<dt><b>-j, --json-protobuf</b></dt> 
<dd>Accept or produce a wrapped JSON format containing: <p> <br/> protobuf_data (base64 encoded) <br/> typedef (optional type definition)</p> <p>This format is useful for tool integration.</p>  </dd>
</dl> <h2>ENCODING</h2>
<p>Enable encoding mode with:</p>
<p> <br/> --encode <br/> -e</p>
<p>In encoding mode, bbpb reads JSON input containing:</p>
<p> <br/> message <br/> typedef</p>
<p>and outputs encoded protobuf bytes to stdout.</p>
<p>If --input-type is provided and the JSON input does not contain a &quot;message&quot; field, the entire input JSON is treated as the message.</p>
<p>With --json-protobuf, output will be a JSON object containing:</p>
<p> <br/> protobuf_data (base64 encoded) <br/> typedef</p>
 <h2>PAYLOAD ENCODING</h2>
<p>bbpb automatically detects and unwraps certain payload wrappers:</p>
<p> <br/> * gzip compressed protobuf <br/> * gRPC-framed protobuf</p>
<p>If detected, the wrapper type is stored in the output JSON as payload_encoding and automatically reapplied during encoding.</p>

<dl> 
<dt><b>-pe, --payload-encoding <i>ENCODING</i></b></dt> 
<dd>Manually override payload encoding. Supported values: <p> <br/> none <br/> gzip <br/> grpc</p>  </dd>
</dl> <h2>EXAMPLES</h2> <h3>Simple decode</h3>
<pre>cat test_data | bbpb -r</pre>
 <h3>Save generated type definition</h3>
<pre>cat test_data | bbpb -ot type.json</pre>
 <h3>Decode using saved type</h3>
<pre>cat test_data | bbpb -it type.json</pre>
 <h3>Decode, edit, re-encode</h3>
<pre>cat test_data | bbpb &gt; message.json
vi message.json
cat message.json | bbpb -e &gt; new_test_data</pre>
 <h2>SEE ALSO</h2>
<p>blackboxprotobuf(3)</p>
 <h2>LICENSE</h2>
<p>Expat</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2018-2026 NCC Group Plc</p>
 <h2>MAN PAGE</h2>
<p>Enkelena Haxhija (EnkelenaH) created this man page based on the upstream README</p>
