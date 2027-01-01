---

title: "gpg-wks-server(1)"
name: "gpg-wks-server"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpg-wks-server/"
description: "gpg-wks-server – Server providing the Web Key Service"
---

<p><b>gpg-wks-server</b> - Server providing the Web Key Service</p> <h2>SYNOPSIS</h2>
<pre><code>gpg-wks-server [options] --receive
gpg-wks-server [options] --cron
gpg-wks-server [options] --list-domains
gpg-wks-server [options] --check-key user-id
gpg-wks-server [options] --install-key file user-id
gpg-wks-server [options] --remove-key user-id
gpg-wks-server [options] --revoke-key user-id</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gpg-wks-server</b> is a server side implementation of the Web Key Service. It receives requests for publication, sends confirmation requests, receives confirmations, and published the key. It also has features to ease the setup and maintenance of a Web Key Directory.</p>
<p>When used with the command <b>--receive</b> a single Web Key Service mail is processed. Commonly this command is used with the option <b>--send</b> to directly send the created mails back. See below for an installation example.</p>
<p>The command <b>--cron</b> is used for regular cleanup tasks. For example non-confirmed requested should be removed after their expire time. It is best to run this command once a day from a cronjob.</p>
<p>The command <b>--list-domains</b> prints all configured domains. Further it creates missing directories for the configuration and prints warnings pertaining to problems in the configuration.</p>
<p>The command <b>--check-key</b> (or just <b>--check</b>) checks whether a key with the given user-id is installed. The process returns success in this case; to also print a diagnostic use the option <b>-v</b>. If the key is not installed a diagnostic is printed and the process returns failure; to suppress the diagnostic, use option <b>-q</b>. More than one user-id can be given; see also option <b>with-file</b>.</p>
<p>The command <b>--install-key</b> manually installs a key into the WKD. The arguments are a file with the keyblock and the user-id to install. If the first argument resembles a fingerprint the key is taken from the current keyring; to force the use of a file, prefix the first argument with &quot;./&quot;. If no arguments are given the parameters are read from stdin; the expected format are lines with the fingerprint and the mailbox separated by a space.</p>
<p>The command <b>--remove-key</b> uninstalls a key from the WKD. The process returns success in this case; to also print a diagnostic, use option <b>-v</b>. If the key is not installed a diagnostic is printed and the process returns failure; to suppress the diagnostic, use option <b>-q</b>.</p>
<p>The command <b>--revoke-key</b> is not yet functional.</p>

 <h2>OPTIONS</h2>
<p><b>gpg-wks-server</b> understands these options:</p>

<dl> 
<dt><b>-C <i>dir</i></b></dt> 
 
<dt><b>--directory <i>dir</i></b></dt> 
<dd>Use <i>dir</i> as top level directory for domains. The default is ‘<i>/var/lib/gnupg/wks</i>’.  </dd> 
<dt><b>--from <i>mailaddr</i></b></dt> 
<dd>Use <i>mailaddr</i> as the default sender address.  </dd> 
<dt><b>--header <i>name</i>=<i>value</i></b></dt> 
<dd>Add the mail header &quot;<i>name</i>: <i>value</i>&quot; to all outgoing mails.  </dd> 
<dt><b>--send</b></dt> 
<dd>Directly send created mails using the <b>sendmail</b> command. Requires installation of that command.  </dd> 
<dt><b>-o <i>file</i></b></dt> 
 
<dt><b>--output <i>file</i></b></dt> 
<dd>Write the created mail also to <i>file</i>. Note that the value <b>-</b> for <i>file</i> would write it to stdout.  </dd> 
<dt><b>--with-dir</b></dt> 
<dd>When used with the command <b>--list-domains</b> print for each installed domain the domain name and its directory name.  </dd> 
<dt><b>--with-file</b></dt> 
<dd>When used with the command <b>--check-key</b> print for each user-id, the address, 'i' for installed key or 'n' for not installed key, and the filename.  </dd> 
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
<p>The Web Key Service requires a working directory to store keys pending for publication. As root create a working directory:</p>
 <pre>  # mkdir /var/lib/gnupg/wks
  # chown webkey:webkey /var/lib/gnupg/wks
  # chmod 2750 /var/lib/gnupg/wks</pre> <p>Then under your webkey account create directories for all your domains. Here we do it for &quot;example.net&quot;:</p>
 <pre>  $ mkdir /var/lib/gnupg/wks/example.net</pre> <p>Finally run</p>
 <pre>  $ gpg-wks-server --list-domains</pre> <p>to create the required sub-directories with the permissions set correctly. For each domain a submission address needs to be configured. All service mails are directed to that address. It can be the same address for all configured domains, for example:</p>
 <pre>  $ cd /var/lib/gnupg/wks/example.net
  $ echo key-submission@example.net &gt;submission-address</pre> <p>The protocol requires that the key to be published is sent with an encrypted mail to the service. Thus you need to create a key for the submission address:</p>
 <pre>  $ gpg --batch --passphrase '' --quick-gen-key key-submission@example.net
  $ gpg -K key-submission@example.net</pre> <p>The output of the last command looks similar to this:</p>
 <pre>  sec   rsa3072 2016-08-30 [SC]
        C0FCF8642D830C53246211400346653590B3795B
  uid           [ultimate] key-submission@example.net
                bxzcxpxk8h87z1k7bzk86xn5aj47intu@example.net
  ssb   rsa3072 2016-08-30 [E]</pre> <p>Take the fingerprint from that output and manually publish the key:</p>
 <pre>  $ gpg-wks-server --install-key C0FCF8642D830C53246211400346653590B3795B \
  &gt;                key-submission@example.net</pre> <p>Finally that submission address needs to be redirected to a script running <b>gpg-wks-server</b>. The <b>procmail</b> command can be used for this: Redirect the submission address to the user &quot;webkey&quot; and put this into webkey's ‘<i>.procmailrc</i>’:</p>
 <pre>:0
* !^From: webkey@example.net
* !^X-WKS-Loop: webkey.example.net
|gpg-wks-server -v --receive \
     --header X-WKS-Loop=webkey.example.net \
     --from webkey@example.net --send</pre> 
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gpg-wks-client/">gpg-wks-client</a></b>(1)</p>
