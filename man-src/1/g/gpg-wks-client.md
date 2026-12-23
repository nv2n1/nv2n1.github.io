---

title: "gpg-wks-client(1)"
name: "gpg-wks-client"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpg-wks-client/"
description: "gpg-wks-client – Client for the Web Key Service"
---

<p><b>gpg-wks-client</b> - Client for the Web Key Service</p> <h2>SYNOPSIS</h2>
<pre><code>gpg-wks-client [options] --supported
    user-id
  
  gpg-wks-client [options] --check user-id
  
  gpg-wks-client [options] --create fingerprint
    user-id
  
  gpg-wks-client [options] --receive
  
  gpg-wks-client [options] --read
  
  gpg-wks-client [options] --mirror
  
  gpg-wks-client [options] --install-key
  
  gpg-wks-client [options] --remove-key
  
  gpg-wks-client [options] --print-wkd-hash
  
  gpg-wks-client [options] --print-wkd-url</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gpg-wks-client</b> is used to send requests to a Web Key Service provider. This is usually done to upload a key into a Web Key Directory.</p>
<p>With the <b>--supported</b> command the caller can test whether a site supports the Web Key Service. The argument is an arbitrary address in the to be tested domain. For example ‘<i>foo@example.net</i>’. The command returns success if the Web Key Service is supported. The operation is silent; to get diagnostic output use the option <b>--verbose</b>. See option <b>--with-colons</b> for a variant of this command.</p>
<p>With the <b>--check</b> command the caller can test whether a key exists for a supplied mail address. The command returns success if a key is available.</p>
<p>The <b>--create</b> command is used to send a request for publication in the Web Key Directory. The arguments are the fingerprint of the key and the user id to publish. The output from the command is a properly formatted mail with all standard headers. This mail can be fed to <b>sendmail(8)</b> or any other tool to actually send that mail. If <b>sendmail(8)</b> is installed the option <b>--send</b> can be used to directly send the created request. If the provider request a 'mailbox-only' user id and no such user id is found, <b>gpg-wks-client</b> will try an additional user id.</p>
<p>The <b>--receive</b> and <b>--read</b> commands are used to process confirmation mails as send from the service provider. The former expects an encrypted MIME messages, the latter an already decrypted MIME message. The result of these commands are another mail which can be send in the same way as the mail created with <b>--create</b>.</p>
<p>The command <b>--install-key</b> manually installs a key into a local directory (see option <b>-C</b>) reflecting the structure of a WKD. The arguments are a file with the keyblock and the user-id to install. If the first argument resembles a fingerprint the key is taken from the current keyring; to force the use of a file, prefix the first argument with &quot;./&quot;. If no arguments are given the parameters are read from stdin; the expected format are lines with the fingerprint and the mailbox separated by a space. The command <b>--remove-key</b> removes a key from that directory, its only argument is a user-id.</p>
<p>The command <b>--mirror</b> is similar to <b>--install-key</b> but takes the keys from the the LDAP server configured for Dirmngr. If no arguments are given all keys and user ids are installed. If arguments are given they are taken as domain names to limit the to be installed keys. The option <b>--blacklist</b> may be used to further limit the to be installed keys.</p>
<p>The command <b>--print-wkd-hash</b> prints the WKD user-id identifiers and the corresponding mailboxes from the user-ids given on the command line or via stdin (one user-id per line).</p>
<p>The command <b>--print-wkd-url</b> prints the URLs used to fetch the key for the given user-ids from WKD. The meanwhile preferred format with sub-domains is used here.</p>
<p>All commands may also be given without the two leading dashes.</p>
 <h2>OPTIONS</h2>
<p><b>gpg-wks-client</b> understands these options:</p>

<dl> 
<dt><b>--send</b></dt> 
<dd>Directly send created mails using the <b>sendmail</b> command. Requires installation of that command.  </dd> 
<dt><b>--with-colons</b></dt> 
<dd>This option has currently only an effect on the <b>--supported</b> command. If it is used all arguments on the command line are taken as domain names and tested for WKD support. The output format is one line per domain with colon delimited fields. The currently specified fields are (future versions may specify additional fields):  </dd>
</dl> 
<dl> 
<dt><b>1 - domain</b></dt> 
<dd>This is the domain name. Although quoting is not required for valid domain names this field is specified to be quoted in standard C manner.  </dd> 
<dt><b>2 - WKD</b></dt> 
<dd>If the value is true the domain supports the Web Key Directory.  </dd> 
<dt><b>3 - WKS</b></dt> 
<dd>If the value is true the domain supports the Web Key Service protocol to upload keys to the directory.  </dd> 
<dt><b>4 - error-code</b></dt> 
<dd>This may contain an gpg-error code to describe certain failures. Use ‘gpg-error CODE’ to explain the code.  </dd> 
<dt><b>5 - protocol-version</b></dt> 
<dd>The minimum protocol version supported by the server.  </dd> 
<dt><b>6 - auth-submit</b></dt> 
<dd>The auth-submit flag from the policy file of the server.  </dd> 
<dt><b>7 - mailbox-only</b></dt> 
<dd>The mailbox-only flag from the policy file of the server.</dd>
</dl> 

<dl> 
<dt><b>--output <i>file</i></b></dt> 
 
<dt><b>-o</b></dt> 
<dd>Write the created mail to <i>file</i> instead of stdout. Note that the value <b>-</b> for <i>file</i> is the same as writing to stdout. If this option is used with the <b>--check</b> command and a key was found it is written to the given file.  </dd> 
<dt><b>--status-fd <i>n</i></b></dt> 
<dd>Write special status strings to the file descriptor <i>n</i>. This program returns only the status messages SUCCESS or FAILURE which are helpful when the caller uses a double fork approach and can't easily get the return code of the process.  </dd> 
<dt><b>-C <i>dir</i></b></dt> 
 
<dt><b>--directory <i>dir</i></b></dt> 
<dd>Use <i>dir</i> as top level directory for the commands <b>--mirror</b>, <b>--install-key</b> and <b>--remove-key</b>. The default is ‘<i>openpgpkey</i>’.   </dd> 
<dt><b>--blacklist <i>file</i></b></dt> 
<dd>This option is used to exclude certain mail addresses from a mirror operation. The format of <i>file</i> is one mail address (just the addrspec, e.g. &quot;postel@isi.edu&quot;) per line. Empty lines and lines starting with a '#' are ignored.  </dd> 
<dt><b>--add-revocs</b></dt> 
 
<dt><b>--no-add-revocs</b></dt> 
<dd>If enabled append revocation certificates for the same addrspec as used in the WKD to the key. Modern gpg version are able to import and apply them for existing keys. Note that when used with the <b>--mirror</b> command the revocation are searched in the local keyring and not in an LDAP directory. The default is <b>--add-revocs</b>.  </dd> 
<dt><b>--verbose</b></dt> 
<dd>Enable extra informational output.  </dd> 
<dt><b>--quiet</b></dt> 
<dd>Disable almost all informational output.  </dd> 
<dt><b>--version</b></dt> 
<dd>Print version of the program and exit.  </dd> 
<dt><b>--help</b></dt> 
<dd>Display a brief help page and exit.  </dd>
</dl>

 <h2>EXAMPLES</h2>
<p>To use the services with clients lacking integrated support, the mailcap mechanism can be used. Simply put:</p> <pre>application/vnd.gnupg.wks; \
  /usr/bin/gpg-wks-client -v --read --send; \
  needsterminal; \
  description=WKS message</pre><p>into the ‘<i>/etc/mailcap</i>’. This assumes that a /usr/lib/sendmail is installed. With this configuration any real mail programs will run gpg-wks-client for messages received from a Web Key Service.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gpg-wks-server/">gpg-wks-server</a></b>(1)</p>
