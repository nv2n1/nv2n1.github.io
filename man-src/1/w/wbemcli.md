---

title: "wbemcli(1)"
name: "wbemcli"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wbemcli/"
description: "wbemcli – independent command line CIM Client"
---

<p>wbemcli – independent command line CIM Client</p> <h2>SYNOPSIS</h2>
<pre><code>wbemcli gc|gcd|dc|ec|ecn|gi|ci|mi|di|ei|ein|ai|ain|ri|rin|gp|sp|cm|cmx [-nl] [-h] [-t] [-cte] [-dx] [-dr] [-noverify] [-cacert file] [-clientcert file] [-clientkey file] [-ac assocClass] [-arc resultClass] [-ar role] [-arr resultRole] objectPath [prop=value[,...]] [prop[,...]]</code></pre><h2>Alternate formats:</h2>
<p>(These symlinks are not installed by the Debian package, but work if created manually.)</p>
<p><b>wbemgc	</b> [<b>-nl</b>] [<b>-h</b>] [<b>-t</b>] [<b>-dx</b>] [<b>-dr</b>] <i>objectPath</i> [<i>prop[,...]]</i></p>
<p><b>wbemgcd	</b> [<b>-nl</b>] [<b>-h</b>] [<b>-t</b>] [<b>-dx</b>] [<b>-dr</b>] <i>objectPath</i></p>
<p><b>wbemdc	</b> [<b>-nl</b>] [<b>-h</b>] [<b>-t</b>] [<b>-dx</b>] [<b>-dr</b>] <i>objectPath</i></p>
<p><b>wbemec	</b> [<b>-nl</b>] [<b>-h</b>] [<b>-t</b>] [<b>-cte]</b> [<b>-dx</b>] [<b>-dr</b>] <i>objectPath</i> [<i>prop[,...]]</i></p>
<p><b>wbemecn	</b> [<b>-nl</b>] [<b>-h</b>] [<b>-t</b>] [<b>-dx</b>] [<b>-dr</b>] <i>objectPath</i></p>
<p><b>wbemgi	</b> [<b>-nl</b>] [<b>-h</b>] [<b>-t</b>] [<b>-dx</b>] [<b>-dr</b>] <i>objectPath</i> [<i>prop[,...]]</i></p>
<p><b>wbemci	</b> [<b>-nl</b>] [<b>-h</b>] [<b>-t</b>] [<b>-dx</b>] [<b>-dr</b>] <i>objectPath</i> [<i>prop=value[,...]]</i></p>
<p><b>wbemmi	</b> [<b>-nl</b>] [<b>-h</b>] [<b>-t</b>] [<b>-dx</b>] [<b>-dr</b>] <i>objectPath</i> [<i>prop=value[,...]]</i></p>
<p><b>wbemdi	</b> [<b>-nl</b>] [<b>-h</b>] [<b>-t</b>] [<b>-dx</b>] [<b>-dr</b>] <i>objectPath</i></p>
<p><b>wbemei	</b> [<b>-nl</b>] [<b>-h</b>] [<b>-t</b>] [<b>-cte]</b> [<b>-dx</b>] [<b>-dr</b>] <i>objectPath</i> [<i>prop[,...]]</i></p>
<p><b>wbemein	</b> [<b>-nl</b>] [<b>-h</b>] [<b>-t</b>] [<b>-dx</b>] [<b>-dr</b>] <i>objectPath</i></p>
<p><b>wbemai	</b> [<b>-nl</b>] [<b>-h</b>] [<b>-t</b>] [<b>-cte]</b> [<b>-dx</b>] [<b>-dr</b>] [<b>-ac</b><i> assocClass]</i> [<b>-arc</b><i> resultClass]</i> [<b>-ar</b><i> role]</i> [<b>-arr</b><i> resultRole]</i> <i>objectPath</i> [<i>prop[,...]]</i></p>
<p><b>wbemain	</b> [<b>-nl</b>] [<b>-h</b>] [<b>-t</b>] [<b>-dx</b>] [<b>-dr</b>] [<b>-ac</b><i> assocClass]</i> [<b>-arc</b><i> resultClass]</i> [<b>-ar</b><i> role]</i> [<b>-arr</b><i> resultRole]</i> <i>objectPath</i></p>
<p><b>wbemri	</b> [<b>-nl</b>] [<b>-h</b>] [<b>-t</b>] [<b>-cte]</b> [<b>-dx</b>] [<b>-dr</b>] [<b>-arc</b><i> resultClass]</i> [<b>-ar</b><i> role]</i> <i>objectPath</i> [<i>prop[,...]]</i></p>
<p><b>wbemrin	</b> [<b>-nl</b>] [<b>-h</b>] [<b>-t</b>] [<b>-dx</b>] [<b>-dr</b>] [<b>-arc</b><i> resultClass]</i> [<b>-ar</b><i> role]</i> <i>objectPath</i></p>
<p><b>wbemgp	</b> [<b>-nl</b>] [<b>-h</b>] [<b>-t</b>] [<b>-dx</b>] [<b>-dr</b>] <i>objectPath</i> <i>prop</i></p>
<p><b>wbemsp	</b> [<b>-nl</b>] [<b>-h</b>] [<b>-t</b>] [<b>-dx</b>] [<b>-dr</b>] <i>objectPath</i> <i>prop=value</i></p>
<p><b>wbemcm	</b> [<b>-nl</b>] [<b>-h</b>] [<b>-t</b>] [<b>-dx</b>] [<b>-dr</b>] <i>objectPath</i> <i>method[.param=value[,...]]</i></p>
<p><b>wbemcmx	</b> [<b>-nl</b>] [<b>-h</b>] [<b>-t</b>] [<b>-dx</b>] [<b>-dr</b>] <i>objectPath</i> <i>method[.param=value[,...]]</i></p> <h2>DESCRIPTION</h2>
<p><i>wbemcli</i> is a command line based CIM Client. It uses one of the <i>gc|gcd|dc|ec|ecn|gi|ci|mi|di|ei|ein|ai|ain|ri|rin|gp|sp|cm|cmx</i> operations and the fully qualified path to the CIM Object to get to the host and execute the specified operation. This implementation is CIMOM library independent and can be used with all WBEM compliant CIMOM implementations. The <i>objectPath</i> parameter is used to locate the CIM object and has the following format:</p>

<pre><b>	&lt;scheme&gt;://[user:pwd@]&lt;host&gt;:&lt;port&gt;/&lt;namespace[/..]&gt;:&lt;classname&gt;[.&lt;key=value[,..]&gt;]</b></pre>
<dl> 
<dt>The <i>objectPath</i> should be enclosed in single quotes so that double quoted</dt> 
<dd>strings are perserved by the command line shell. Refer to the examples section.</dd> 
<dt>The only scheme supported is http. Example:</dt> 
<dd> <pre><b>	http://krz:xyz@localhost:5988/root/cimv2:rpm_package.name=glibc</b></pre> </dd>
</dl>
<p>The <i>prop=value[,...]</i> parameter is used to specify &lt;Property&gt;=&lt;Value&gt; pairs for the ci, mi and sp operations. Only one &lt;Property&gt;=&lt;Value&gt; pair must be specified for the sp operation.</p>
<dl> 
<dt>Example:</dt> 
<dd><b>stringProp=&quot;a string&quot;,booleanProp=true,numericProp=25</b></dd> 
<dt>Arrays of property values are supported by specifying additional values</dt> 
<dd>separated by commas</dd> 
<dt>Example:</dt> 
<dd><b>stringProp=&quot;a string&quot;,&quot;another string&quot;,numericProp=25,49,12</b></dd>
</dl>
<p>The <i>prop[,...]</i> parameter specifies the properties to be returned. One <i>prop</i> must be specified for the gp operation. For other operations this parameter is optional, if none are specified all properties will be returned.</p>
<dl> 
<dt>Example:</dt> 
<dd><b>stringProp,booleanProp,numericProp</b></dd>
</dl>
<p>The <i>method[.param=value[,...]</i> parameter is used to specify &lt;Parameter&gt;=&lt;Value&gt; pairs for the cm operation.</p>
<dl> 
<dt>Example:</dt> 
<dd><b>Method2Execute.stringParam=&quot;a string&quot;,booleanParam=true,numericParam=25</b></dd> 
<dt>Arrays of property values are supported by specifying additional values</dt> 
<dd>separated by commas</dd> 
<dt>Example:</dt> 
<dd><b>Method2Execute.stringParam=&quot;a string&quot;,&quot;another string&quot;,numericParam=25,49,12</b></dd>
</dl> <h2>OPERATIONS:</h2>
<p>Supported operations are:</p>
<dl> 
<dt><b>gc</b></dt> 
<dd>get class</dd> 
<dt><b>gcd</b></dt> 
<dd>get class definition</dd> 
<dt><b>dc</b></dt> 
<dd>delete class</dd> 
<dt><b>ec</b></dt> 
<dd>enumerate classes</dd> 
<dt><b>ecn</b></dt> 
<dd>enumerate class names</dd> 
<dt><b>gi</b></dt> 
<dd>get instance</dd> 
<dt><b>ci</b></dt> 
<dd>create instance</dd> 
<dt><b>mi</b></dt> 
<dd>modify instance</dd> 
<dt><b>di</b></dt> 
<dd>delete instance</dd> 
<dt><b>ei</b></dt> 
<dd>enumerate instances</dd> 
<dt><b>ein</b></dt> 
<dd>enumerate instance names</dd> 
<dt><b>ai</b></dt> 
<dd>enumerate association instances</dd> 
<dt><b>ain</b></dt> 
<dd>enumerate association instance names</dd> 
<dt><b>ri</b></dt> 
<dd>enumerate reference instances</dd> 
<dt><b>rin</b></dt> 
<dd>enumerate reference instance names</dd> 
<dt><b>gp</b></dt> 
<dd>get property</dd> 
<dt><b>sp</b></dt> 
<dd>set property</dd> 
<dt><b>cm</b></dt> 
<dd>call method</dd> 
<dt><b>cmx</b></dt> 
<dd>call method (return XML)</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Print a help message</dd> 
<dt><b>-nl</b></dt> 
<dd>Start a new line for every property returned</dd> 
<dt><b>-t</b></dt> 
<dd>Append array ([]), reference (&amp;) and key property (#) indicators to property names</dd> 
<dt><b>-cte</b></dt> 
<dd>Enable support for chunked responses from CIMOM</dd> 
<dt><b>-v</b></dt> 
<dd>Show version information</dd> 
<dt><b>-dx</b></dt> 
<dd>Show XML messages payload as received from CIMOM</dd> 
<dt><b>-dr</b></dt> 
<dd>Delineate references with { } pairs</dd> 
<dt><b>-noverify</b></dt> 
<dd>Do not verify the server certificate for https URLs (useful for testing)</dd> 
<dt><b>-cacert</b></dt> 
<dd>CA certificate file (required for https URLS unless -noverify is specified)</dd> 
<dt><b>-clientcert</b></dt> 
<dd>Client certificate file (if the CIM server requires client certificates)</dd> 
<dt><b>-clientkey</b></dt> 
<dd>Client private key file (required if -clientcert is specified)</dd> 
<dt><b>-ac</b></dt> 
<dd>association class name (ai, ain only)</dd> 
<dt><b>-arc</b></dt> 
<dd>result class name (ai, ain, rin, ri only)</dd> 
<dt><b>-ar</b></dt> 
<dd>role name (ai, ain, rin, ri only)</dd> 
<dt><b>-arr</b></dt> 
<dd>result role name (ai, ain only)</dd>
</dl> <h2>LIBRARIES</h2>
<p><b>wbemcli</b> requires either libghttp, libwww, or winhttp, depending on build options used.</p> <h2>Example</h2>
<p>To get all instances of rpm_packages, i.e. all installed rpm packages on the local system, the following command can be used:</p>
<dl> 
 
<dd><b>wbemcli ei 'http://localhost:5988/root/cimv2:rpm_package'</b></dd>
</dl>
<p>The get instance operation can be specified to get more information about a certain package:</p>
<dl> 
 
<dd><b>wbemcli gi 'http://localhost:5988/root/cimv2:rpm_package.name=&quot;glibc&quot;'</b></dd>
</dl>
<p>The create instance (ci) operation can be called using the following format example. Property values can also be specified/add to the sytax.</p>
<dl> 
 
<dd><b>wbemcli ci 'http://localhost:5988/root/cimv2:TST_InstanceProperties.CreationClassName=&quot;TST_InstanceProperties&quot;,Id=&quot;Instance #2&quot;' 'CreationClassName=&quot;TST_InstanceProperties&quot;,Id=&quot;Instance #2&quot;,Property_string2=&quot;This is instance#2&quot;,Property_uint8=250'</b></dd> 
 

</dl>
<p>More command line examples can be found from the wbemcli/samples directory.</p>
<dl> 
 

</dl> <h2>Host indirection support</h2>
<p>The scheme and host specification in the object path can be replaced by an arbitrary token that will be used to locate the proper scheme and host specification in ./wbemcli.ind or any file specified via the WBEMCLI_IND environment variable. The format of this file is as follows:</p>
<dl> 
<dt><b>	&lt;token&gt;: &lt;scheme&gt;://[user:pwd@]&lt;host&gt;:&lt;port&gt;</b></dt> 
 
<dt>Assuming the following entry in ./wbemcli.ind:</dt> 
 
<dt><b>	myCimom: http://localhost:5988</b></dt> 
 
<dt>The example in the previous section can then be specified as:</dt> 

<dd><b>	wbemcli gi 'myCimom/root/cimv2:rpm_package.name=&quot;glibc&quot;'</b></dd></dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>WBEMCLI_CURL_SSLVERSION</b></dt> 
<dd>Specifies the SSL protocol that will be used. Valid values are SSLv2, SSLv3, TLSv1, TLSv1.0 (TLSv1_0), TLSv1.1 (TLSv1_1) or TLSv1.2 (TLSv1_2). If this variable is not set, wbemcli will attempt to figure out the remote SSL protocol version.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/ssl/certs/ca-certificates.crt</i></dt> 
<dd>The default CA certificate file. Can be overridden with -cacert.</dd>
</dl> <h2>EXIT CODES</h2>
<dl> 
<dt>0</dt> 
<dd>Normal termination.</dd> 
<dt>16</dt> 
<dd>Abnormal termination, see diagnostics printed to the standard error.</dd>
</dl> <h2>AUTHOR</h2>
<p>Adrian Schuur &lt;schuur@de.ibm.com&gt;</p> <h2>BUGS</h2>
<p>The SBLIM project maintains a mailing list to which you should direct all questions regarding sfcb, sfcc, wbemcli, or any of the SBLIM providers. To subscribe to this mailing list visit</p>
<dl> 
 
<dd>http://lists.sourceforge.net/lists/listinfo/sblim-issues</dd>
</dl>
<p>The SBLIM Project Bug tracking page can be found at</p>
<dl> 
 
<dd>http://sourceforge.net/tracker/?group_id=128809&amp;atid=712784</dd>
</dl> <h2>COPYRIGHT</h2>
<p>(C) Copyright IBM Corp. 2002, 2004, 2005, 2009</p> <h2>AVAILABILITY</h2>
<p>wbemcli is a part of the SBLIM project. The most recent version is available on the web at</p>
<dl> 
 
<dd>http://sblim.sourceforge.net/</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>cimserver</b>(1)</p>
