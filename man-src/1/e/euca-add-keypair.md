---

title: "euca-add-keypair(1)"
name: "euca-add-keypair"
section: "1"
letter: "e"
url: "/docs/linux/man/1-euca-add-keypair/"
description: "euca-add-keypair – Eucalyptus tool: Creates a new key pair for use with instances."
---

<p> euca-add-keypair &#8211; Eucalyptus tool: Creates a new key pair for use with instances.</p>
<h2>DESCRIPTION</h2>
<p> Creates a new key pair for use with instances. </p>
<p> euca-add-keypair [-h, <code>--help]</code> [&#8211;version] [&#8211;debug] keypair_name </p>
<p> REQUIRED PARAMETERS </p>
<p> keypair_name &#8211; unique name for a keypair to create. </p>
<p> OPTIONAL PARAMETERS </p>
<p> <code>-a</code>, <code>--access-key</code> User&#8217;s Access Key ID. </p>
<p> <code>-s</code>, <code>--secret-key</code> User&#8217;s Secret Key. </p>
<p> <code>-U</code>, <code>--url</code> URL of the Cloud to connect to. </p>
<p> <code>--config</code> Read credentials and cloud settings from the</p>
<dl>
<dd> specified config file (defaults to $HOME/.eucarc or /etc/euca2ools/eucarc).</dd></dl>
<p> <code>-h</code>, <code>--help</code> Display this help message. </p>
<p> <code>--version</code> Display the version of this tool. </p>
<p> <code>--debug</code> Turn on debugging. </p>
<p> Euca2ools will use the environment variables EC2_URL, EC2_ACCESS_KEY, EC2_SECRET_KEY, EC2_CERT, EC2_PRIVATE_KEY, S3_URL, EUCALYPTUS_CERT by default. </p>
