---
title: "mllp_send(1)"
name: "mllp_send"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mllp_send/"
description: "mllp_send – MLLP network client"
---

<p>mllp_send – MLLP network client</p>
<p>python-hl7 features a simple network client, <b>mllp_send</b>, which reads HL7 messages from a file or <b>sys.stdin</b> and posts them to an MLLP server. <b>mllp_send</b> is a command-line wrapper around <b>hl7.client.MLLPClient</b>. <b>mllp_send</b> is a useful tool for testing HL7 interfaces or resending logged messages:</p>

<pre>$ mllp_send --file sample.hl7 --port 6661 mirth.example.com
MSH|^~\&amp;|LIS|Example|Hospital|Mirth|20111207105244||ACK^A01|A234244|P|2.3.1|
MSA|AA|234242|Message Received Successfully|
</pre> <h2>USAGE</h2>
<pre>Usage: mllp_send [options] &lt;server&gt;
Options:
  -h, --help            show this help message and exit
  -p PORT, --port=PORT  port to connect to
  -f FILE, --file=FILE  read from FILE instead of stdin
  -q, --quiet           do not print status messages to stdout
  --loose               allow file to be a HL7-like object (\r\n instead of
                        \r). Can ONLY send 1 message. Requires --file option
                        (no stdin)
</pre> <h2>INPUT FORMAT</h2>
<p>By default, <b>mllp_send</b> expects the <b>FILE</b> or stdin input to be a properly formatted HL7 message (carriage returns separating segments) wrapped in a MLLP stream (<b>&lt;SB&gt;message1&lt;EB&gt;&lt;CR&gt;&lt;SB&gt;message2&lt;EB&gt;&lt;CR&gt;...</b>).</p>
<p>However, it is common, especially if the file has been manually edited in certain text editors, that the ASCII control characters will be lost and the carriage returns will be replaced with the platform's default line endings. In this case, <b>mllp_send</b> provides the <b>--loose</b> option, which attempts to take something that &quot;looks like HL7&quot; and convert it into a proper HL7 message. Currently the <b>--loose</b> option can only handle 1 HL7 message per file (it causes <b>mllp_send</b> to assume the whole file is one HL7 message).</p> <h2>ADDITIONAL RESOURCES</h2> <dl> 
<dt>•</dt> 
<dd><i>http://python-hl7.readthedocs.org</i></dd>
</dl>
<h2>AUTHOR</h2>
<p>John Paulett</p> <h2>COPYRIGHT</h2>
<p>2011, John Paulett</p>
