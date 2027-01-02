---
title: "ipfixcol2-json-output(7)"
name: "ipfixcol2-json-output"
section: "7"
letter: "i"
url: "/docs/linux/man/7-ipfixcol2-json-output/"
description: "ipfixcol2-json-output – JSON (output plugin)"
---

<p>ipfixcol2-json-output - JSON (output plugin)</p> <h2>Description</h2>
<p>The plugin converts IPFIX flow records into JSON format and sends them to remote destinations over network, stores them into files or prints them on standard output. Some elements (timestamps, IP/MAC addresses, TCP flags, etc.) can be converted into human readable format. Others are represented as plain numbers.</p>
<p>Each flow record is converted individually and send to outputs where at least one output method must be configured. All fields in an IPFIX record are formatted as: &lt;field name&gt;:&lt;value&gt;, where the <i>field name</i> represents a name of a corresponding Information Element as &quot;&lt;Enterprise Name&gt;:&lt;Information Element Name&gt;&quot; and <i>value</i> is a number, string, boolean or null (if conversion from IPFIX to JSON fails or it is a zero-length field). The Enterprise Name is a name of an organization that manages the field, such as IANA, CISCO, etc.</p>
<p>If the field name and type is unknown and &quot;ignoreUnknown&quot; option is disabled, the field name use format 'enXX:idYY' where XX is an Enterprise Number and YY is an Information Element ID. See notes for instructions on how to add missing definitions of Information Elements.</p>
<p>Flow records with structured data types (basicList, subTemplateList and subTemplateMultiList) are supported. See the particular section below for information about the formatting of these types.</p> <h2>Example output</h2>
<p>The following output is for illustration purpose only. Available IPFIX fields depend on a structure of records that your exporter sends. See documentation of the exporter, if you want to change available IPFIX fields.</p> 
<pre>{
    &quot;@type&quot;: &quot;ipfix.entry&quot;,
    &quot;iana:octetDeltaCount&quot;: 3568720,
    &quot;iana:packetDeltaCount&quot;: 2383,
    &quot;iana:flowStartMilliseconds&quot;: &quot;2018-05-11T19:44:29.006Z&quot;,
    &quot;iana:flowEndMilliseconds&quot;: &quot;2018-05-11T19:44:30.364Z&quot;,
    &quot;iana:ingressInterface&quot;: 1,
    &quot;iana:ipVersion&quot;: 4,
    &quot;iana:sourceIPv4Address&quot;: &quot;192.168.0.100&quot;,
    &quot;iana:destinationIPv4Address&quot;: &quot;192.168.0.101&quot;,
    &quot;iana:ipClassOfService&quot;: 0,
    &quot;iana:ipTTL&quot;: 62,
    &quot;iana:protocolIdentifier&quot;: &quot;TCP&quot;,
    &quot;iana:tcpControlBits&quot;: &quot;.AP.S.&quot;,
    &quot;iana:sourceTransportPort&quot;: 47200,
    &quot;iana:destinationTransportPort&quot;: 20810,
    &quot;iana:egressInterface&quot;: 0,
    &quot;iana:samplingInterval&quot;: 0,
    &quot;iana:samplingAlgorithm&quot;: 0
}
</pre>
<p>The plugin can produce multiple record types, which are always distinguished by &quot;@type&quot; key:</p> <dl> 
<dt><b><b>ipfix.entry</b></b></dt> 
<dd>Flow record captured by the exporter as shown in the example above. This record is always converted and it is the most common type.</dd> 
<dt><b><b>ipfix.optionsEntry</b></b></dt> 
<dd>Record containing additional information provided by the exporter to the collector. Usually it is used for information about the exporter configuration (such as packet sampling) and flow export statistics. Periodicity and content of the record always depends on the particular exporter. By default, record conversion is disabled, see <b>ignoreOptions</b> parameter in the configuration section.</dd> 
<dt><b><b>ipfix.template</b> and <b>ipfix.optionsTemplate</b></b></dt> 
<dd>Records describing structure of flow records (i.e. <b>ipfix.entry</b>) and options records (i.e. <b>ipfix.optionsEntry</b>), respectively. These types are usually useful only for exporter analytics. Periodicity of these records usually depends on the exporter and used transport protocol. For example, for connection over UDP it corresponds to &quot;template refresh interval&quot; configured on the exporter. However, for TCP and SCTP sessions, the template records are usually sent only once immediately after session start. By default, template record conversion is disabled, see <b>templateInfo</b> parameter in the configuration section.</dd>
</dl><h2>Example configuration</h2>
<p>Below you see a complex configuration with all available output options enabled. Don't forget to remove (or comment) outputs that you don't want to use!</p> 
<pre>&lt;output&gt;
    &lt;name&gt;JSON output&lt;/name&gt;
    &lt;plugin&gt;json&lt;/plugin&gt;
    &lt;params&gt;
        &lt;tcpFlags&gt;formatted&lt;/tcpFlags&gt;
        &lt;timestamp&gt;formatted&lt;/timestamp&gt;
        &lt;protocol&gt;formatted&lt;/protocol&gt;
        &lt;ignoreUnknown&gt;true&lt;/ignoreUnknown&gt;
        &lt;ignoreOptions&gt;true&lt;/ignoreOptions&gt;
        &lt;nonPrintableChar&gt;true&lt;/nonPrintableChar&gt;
        &lt;octetArrayAsUint&gt;true&lt;/octetArrayAsUint&gt;
        &lt;numericNames&gt;false&lt;/numericNames&gt;
        &lt;splitBiflow&gt;false&lt;/splitBiflow&gt;
        &lt;detailedInfo&gt;false&lt;/detailedInfo&gt;
        &lt;templateInfo&gt;false&lt;/templateInfo&gt;
        &lt;outputs&gt;
            &lt;!-- Choose one or more of the following outputs --&gt;
            &lt;server&gt;
                &lt;name&gt;Local server&lt;/name&gt;
                &lt;port&gt;8000&lt;/port&gt;
                &lt;blocking&gt;no&lt;/blocking&gt;
            &lt;/server&gt;
            &lt;send&gt;
                &lt;name&gt;Send to my server&lt;/name&gt;
                &lt;ip&gt;127.0.0.1&lt;/ip&gt;
                &lt;port&gt;8000&lt;/port&gt;
                &lt;protocol&gt;tcp&lt;/protocol&gt;
                &lt;blocking&gt;no&lt;/blocking&gt;
            &lt;/send&gt;
            &lt;print&gt;
                &lt;name&gt;Printer to standard output&lt;/name&gt;
            &lt;/print&gt;
            &lt;file&gt;
                &lt;name&gt;Store to files&lt;/name&gt;
                &lt;path&gt;/tmp/ipfixcol/flow/%Y/%m/%d/&lt;/path&gt;
                &lt;prefix&gt;json.&lt;/prefix&gt;
                &lt;timeWindow&gt;300&lt;/timeWindow&gt;
                &lt;timeAlignment&gt;yes&lt;/timeAlignment&gt;
                &lt;compression&gt;none&lt;/compression&gt;
            &lt;/file&gt;
            &lt;kafka&gt;
                &lt;name&gt;Send to Kafka&lt;/name&gt;
                &lt;brokers&gt;127.0.0.1&lt;/brokers&gt;
                &lt;topic&gt;ipfix&lt;/topic&gt;
                &lt;blocking&gt;false&lt;/blocking&gt;
                &lt;partition&gt;unassigned&lt;/partition&gt;
                &lt;!-- Zero or more additional properties --&gt;
                &lt;property&gt;
                    &lt;key&gt;compression.codec&lt;/key&gt;
                    &lt;value&gt;lz4&lt;/value&gt;
                &lt;/property&gt;
            &lt;/kafka&gt;
        &lt;/outputs&gt;
    &lt;/params&gt;
&lt;/output&gt;
</pre>
<h2>Parameters</h2>
<p>Formatting parameters:</p> <dl> 
<dt><b><b>tcpFlags</b></b></dt> 
<dd>Convert TCP flags to common textual representation (formatted, e.g. &quot;.A..S.&quot;) or to a number (raw). [values: formatted/raw, default: formatted]</dd> 
<dt><b><b>timestamp</b></b></dt> 
<dd>Convert timestamp to ISO 8601 textual representation (all timestamps in UTC and milliseconds, e.g. &quot;2018-01-22T09:29:57.828Z&quot;) or to a unix timestamp (all timestamps in milliseconds). [values: formatted/unix, default: formatted]</dd> 
<dt><b><b>protocol</b></b></dt> 
<dd>Convert protocol identification to formatted style (e.g. instead 6 writes &quot;TCP&quot;) or to a number. [values: formatted/raw, default: formatted]</dd> 
<dt><b><b>ignoreUnknown</b></b></dt> 
<dd>Skip unknown Information Elements (i.e. record fields with unknown name and data type). If disabled, data of unknown elements are formatted as unsigned integer or hexadecimal values. For more information, see <b>octetArrayAsUint</b> option. [values: true/false, default: true]</dd> 
<dt><b><b>ignoreOptions</b></b></dt> 
<dd>Skip non-flow records used for reporting metadata about IPFIX Exporting and Metering Processes (i.e. records described by Options Templates). [values: true/false, default: true]</dd> 
<dt><b><b>nonPrintableChar</b></b></dt> 
<dd>Ignore non-printable characters (newline, tab, control characters, etc.) in IPFIX strings. If disabled, these characters are escaped on output. [values: true/false, default: true]</dd> 
<dt><b><b>octetArrayAsUint</b></b></dt> 
<dd>Converter each IPFIX field with octetArray type (including IPFIX fields with unknown definitions) as unsigned integer if the size of the field is less or equal to 8 bytes. Fields with the size above the limit are always converted as string representing hexadecimal value, which is typically in network byte order (e.g. &quot;0x71E1&quot;). Keep on mind, that there might be octetArray fields with variable length that might be interpreted differently based on their size. If disabled, octetArray fields are never interpreted as unsigned integers. [values: true/false, default: true]</dd> 
<dt><b><b>numericNames</b></b></dt> 
<dd>Use only short identification of Information Elements (i.e. &quot;enXX:idYY&quot;). If enabled, the short version is used even if the definition of the field is known. This option can help to create a shorter JSON records with key identifiers which are independent on the internal configuration. [values: true/false, default: false]</dd> 
<dt><b><b>splitBiflow</b></b></dt> 
<dd>In case of Biflow records, split the record to two unidirectional flow records. Non-biflow records are unaffected. [values: true/false, default: false]</dd> 
<dt><b><b>detailedInfo</b></b></dt> 
<dd>Add additional information about the IPFIX message (such as export time, Observation Domain ID, IP address of the exporter, etc.) to which each record belongs. Additional fields starts with &quot;ipfix:&quot; prefix. [values: true/false, default: false]</dd> 
<dt><b><b>templateInfo</b></b></dt> 
<dd>Convert Template and Options Template records. See the particular section below for information about the formatting of these records. [values: true/false, default: false]</dd>
</dl>
<p> <br/> ----</p>

<p>Output types: At least one of the following output must be configured. Multiple server/send/file/kafka outputs can be used at the same time if the outputs are not in collision with each other.</p> <dl> 
<dt><b><b>server</b></b></dt> 
<dd>TCP (push) server provides data on a local port. Converted records are automatically send to all clients that are connected to the port. To test the server you can use, for example, <b><a href="/docs/linux/man/1-ncat/">ncat</a>(1)</b> utility: &quot;<b>ncat &lt;server ip&gt; &lt;port&gt;</b>&quot;.</dd>
</dl> <dl> 
<dt><b><b>name</b></b></dt> 
<dd>Identification name of the output. Used only for readability.</dd> 
<dt><b><b>port</b></b></dt> 
<dd>Local port number of the server.</dd> 
<dt><b><b>blocking</b></b></dt> 
<dd>Enable blocking on TCP sockets (true/false). If blocking mode is disabled and a client is not able to retrieve records fast enough, some flow records may be dropped (only individual clients are affected). On the other hand, if the blocking mode is enabled, no records are dropped. However, if at least one client is slow, the plugin waits (i.e. blocks) until data are send. This can significantly slow down the whole collector and other output plugins because processing records is suspended. In the worst-case scenario, if the client is not responding at all, the whole collector is blocked! Therefore, it is usually preferred (and much safer) to disable blocking.</dd>
</dl>
<dl> 
<dt><b><b>send</b></b></dt> 
<dd>Send records over network to a client. If the destination is not reachable or the client is disconnected, the plugin drops all records and tries to reconnect every 5 seconds. As with the server, you can verify functionality using <b><a href="/docs/linux/man/1-ncat/">ncat</a>(1)</b> utility: &quot;<b>ncat -lk &lt;local ip&gt; &lt;local port&gt;</b>&quot;</dd>
</dl> <dl> 
<dt><b><b>name</b></b></dt> 
<dd>Identification name of the output. Used only for readability.</dd> 
<dt><b><b>ip</b></b></dt> 
<dd>IP address or domain name of the client</dd> 
<dt><b><b>port</b></b></dt> 
<dd>Remote port number</dd> 
<dt><b><b>protocol</b></b></dt> 
<dd>Transport protocol: TCP or UDP (this field is case insensitive)</dd> 
<dt><b><b>blocking</b></b></dt> 
<dd>Enable blocking on a socket (true/false). See the description of this property at the server output.</dd>
</dl>
<dl> 
<dt><b><b>file</b></b></dt> 
<dd>Store data to files.</dd>
</dl> <dl> 
<dt><b><b>name</b></b></dt> 
<dd>Identification name of the output. Used only for readability.</dd> 
<dt><b><b>path</b></b></dt> 
<dd>The path specifies storage directory for data collected by the plugin. Format specifiers for day, month, etc. are supported so you can create suitable directory hierarchy. See &quot;strftime&quot; for conversion specification. (Note: UTC time)</dd> 
<dt><b><b>prefix</b></b></dt> 
<dd>Specifies name prefix for output files.</dd> 
<dt><b><b>timeWindow</b></b></dt> 
<dd>Specifies the time interval in seconds to rotate files [minimum 60, default 300]</dd> 
<dt><b><b>timeAlignment</b></b></dt> 
<dd>Align file rotation with next N minute interval (yes/no).</dd> 
<dt><b><b>compression</b></b></dt> 
<dd>Data compression helps to significantly reduce size of output files. Following compression algorithms are available:</dd>
</dl> <dl> 
<dt><b><b>none</b></b></dt> 
<dd>Compression disabled [default]</dd> 
<dt><b><b>gzip</b></b></dt> 
<dd>GZIP compression</dd>
</dl>
<dl> 
<dt><b><b>kafka</b></b></dt> 
<dd>Send data to Kafka i.e. Kafka producer. <p><b>Warning:</b> Library librdkafka &lt; <b>1.5.0</b> contains a bug which might prevent the plugin from starting. If so, use <b>json-kafka</b> output plugin which implements workaround for this issue.</p> </dd>
</dl> <dl> 
<dt><b><b>name</b></b></dt> 
<dd>Identification name of the output. Used only for readability.</dd> 
<dt><b><b>brokers</b></b></dt> 
<dd>Initial list of brokers as a CSV list of broker &quot;host&quot; or &quot;host:port&quot;.</dd> 
<dt><b><b>topic</b></b></dt> 
<dd>Kafka topic to produce to.</dd> 
<dt><b><b>partition</b></b></dt> 
<dd>Partition number to produce to. If the value is &quot;unassigned&quot;, then the default random distribution is used. [default: &quot;unassigned&quot;]</dd> 
<dt><b><b>brokerVersion</b></b></dt> 
<dd>Older broker versions (before 0.10.0) provide no way for a client to query for supported protocol features making it impossible for the client to know what features it may use. As a workaround a user may set this property to the expected broker version and the client will automatically adjust its feature set. [default: &lt;empty&gt;]</dd> 
<dt><b><b>blocking</b></b></dt> 
<dd>Enable blocking on produce. If disabled and a cluster is down or not able to retrieve records fast enough, some flow records may be dropped. On the other hand, if enabled, no records are dropped. However, if the cluster is slow or not accessible at all, the plugin waits (i.e. blocks) until data are send. This can significantly slow down or block(!) the whole collector and other output plugins [true/false, default: false]</dd> 
<dt><b><b>performanceTuning</b></b></dt> 
<dd>By default, the connection provided by librdkafka is not optimized for high throughput required for transport of JSON records. This option adds optional library parameters, which reduces messaging overhead and significantly improves throughput. In particular, Kafka message capacity is increased and maximal buffering interval is prolonged. These options can be overwritten by user defined properties. [true/false, default: true]</dd> 
<dt><b><b>property</b></b></dt> 
<dd>Additional configuration properties of librdkafka library as key/value pairs. Multiple &lt;property&gt; parameters, which can improve performance, can be defined. See the project website for the full list of supported options. Keep on mind that some options might not be available in all versions of the library.</dd>
</dl>
<dl> 
<dt><b><b>print</b></b></dt> 
<dd>Write data on standard output.</dd>
</dl> <dl> 
<dt><b><b>name</b></b></dt> 
<dd>Identification name of the output. Used only for readability.</dd>
</dl>
<h2>Notes</h2>
<p>If one or more Information Element definitions are missing, you can easily add them. All definitions are provided by libfds &lt;https://github.com/CESNET/libfds/&gt; library. See the project website for help.</p>
<p>If a flow record contains multiple occurrences of the same Information Element, their values are stored into a single name/value pair as JSON array. Order of the values in the array corresponds to their order in the flow record.</p>
<p>For higher performance, it is advisable to use non-formatted conversion of IPFIX data types. In that case, you should prefer, for example, timestamps as numbers over ISO 8601 strings and numeric identifiers of fields as they are usually shorted.</p> <h2>Structured data types</h2>
<p>Flow records can be extended with structured data types (as described in RFC6313). Each of these types are formatted as JSON objects with &quot;@type&quot; field which helps to distinguish its formatting. Moreover, as the standard describes, the semantic of the list is also included.</p>
<p>Converted <i>basicList</i> contains &quot;fieldID&quot; with the Information Element identifier of zero or more Information Element(s) contained in the list. All values are stored as a JSON array in &quot;data&quot; field.</p> 
<pre>{
    &quot;example:blField&quot;: {
        &quot;@type&quot;: &quot;basicList&quot;,
        &quot;semantic&quot;: &quot;anyOf&quot;,
        &quot;fieldID&quot;: &quot;iana:octetDeltaCount&quot;,
        &quot;data&quot;: [23, 34, 23]
    }
}
</pre>
<p>Converted <i>subTemplateList</i> contains only additional &quot;data&quot; field with array of zero or more JSON objects. As all nested JSON object are described by the same IPFIX Template, it's guaranteed the their structure is also the same. The &quot;semantic&quot; field indicates the relationship among the different JSON objects.</p> 
<pre>{
    &quot;example:stlField&quot;: {
        &quot;@type&quot;: &quot;subTemplateList&quot;,
        &quot;semantic&quot;: &quot;allOf&quot;,
        &quot;data&quot;: [
            {&quot;keyA.1&quot;: &quot;value1&quot;, &quot;keyA.2&quot;: &quot;value2&quot;},
            {&quot;keyB.1&quot;: &quot;value1&quot;, &quot;keyB.2&quot;: &quot;value2&quot;},
        ]
    }
}
</pre>
<p>Converted <i>subTemplateMultiList</i> is similar to the previous type, however, sub-records can be even more nested. The &quot;data&quot; field contains a JSON array with zero or more nested JSON arrays. Each nested array contains zero or more JSON objects and it's guaranteed that JSON objects in the same array have the same structure. The &quot;semantic&quot; field indicates top-level relationship among the nested arrays.</p> 
<pre>{
    &quot;example:stmlField&quot;: {
        &quot;@type&quot;: &quot;subTemplateMultiList&quot;,
        &quot;semantic&quot;: &quot;allOf&quot;,
        &quot;data&quot; : [
            [
                {&quot;keyA.1&quot;: &quot;value1&quot;, &quot;keyA.2&quot;: &quot;value2&quot;},
                {&quot;keyB.1&quot;: &quot;value1&quot;, &quot;keyB.2&quot;: &quot;value2&quot;},
            ],
            [
                {&quot;idA.1&quot;: &quot;something&quot;, &quot;idB.1&quot;: 123}
            ]
        ]
    }
}
</pre>
<p>Keep on mind that all structures can be nested in each other.</p> <h2>Template and Options Template records</h2>
<p>These records are converted only if <b>&lt;templateInfo&gt;</b> option is enabled.</p>
<p><i>Template record</i> describes structure of flow records, and its &quot;@type&quot; is &quot;ipfix.template&quot;. Converted Template record contains &quot;ipfix:templateId&quot; field, which is unique to the Transport Session and Observation Domain, and &quot;ipfix:fields&quot;, which is an array of JSON objects specifying fields of flow records.</p> 
<pre>{
    &quot;@type&quot;: &quot;ipfix.template&quot;,
    &quot;ipfix:templateId&quot;: 49171,
    &quot;ipfix:fields&quot;: [
        {
            &quot;ipfix:elementId&quot;: 16399,
            &quot;ipfix:enterpriseId&quot;: 6871,
            &quot;ipfix:fieldLength&quot;: 1
        }, {
            &quot;ipfix:elementId&quot;: 184,
            &quot;ipfix:enterpriseId&quot;: 29305,
            &quot;ipfix:fieldLength&quot;: 4
        }, {
            ...
        }
    ]
}
</pre>
<p><i>Options Template record</i> describes structure of additional information for the collector, such as sampling configuration, export statistics, etc. The description is converted to a record with &quot;@type&quot; equal to &quot;ipfix.optionsEntry&quot;. Converted Options Template record is similar to the previous type, however, it contains additional &quot;ipfix:scopeCount&quot; field, which specifies number of scope fields in the record. A scope count of N specifies that the first N field specifiers are scope fields.</p> 
<pre>{
    &quot;@type&quot;: &quot;ipfix.optionsTemplate&quot;,
        &quot;ipfix:templateId&quot;: 53252,
        &quot;ipfix:scopeCount&quot;: 1,
        &quot;ipfix:fields&quot;: [
            {
                    &quot;ipfix:elementId&quot;: 130,
                    &quot;ipfix:enterpriseId&quot;: 0,
                    &quot;ipfix:fieldLength&quot;: 4
            }, {
                    &quot;ipfix:elementId&quot;: 103,
                    &quot;ipfix:enterpriseId&quot;: 6871,
                    &quot;ipfix:fieldLength&quot;: 4
            }, {
            ...
        }
    ]
}
</pre>
<h2>Author</h2>
<p>Lukáš Huták (lukas.hutak@cesnet.cz), Petr Velan (petr.velan@cesnet.cz)</p> <h2>Copyright</h2>
<p>Copyright © 2019 CESNET, z.s.p.o.</p>
