---
title: "caff(1)"
name: "caff"
section: "1"
letter: "c"
url: "/docs/linux/man/1-caff/"
description: "caff – CA – Fire and Forget"
---

<p>caff -- CA – Fire and Forget</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>caff</b> [-eERS] [-m <i>yes|ask-yes|ask-no|no</i>] [-u <i>yourkeyid</i>] <i>keyid</i> [<i>keyid</i> ..]</dt> 
 
<dt><b>caff</b> [-eERS] [-m <i>yes|ask-yes|ask-no|no</i>] [-u <i>yourkeyid</i>] [<i>keyid</i> ..] &lt;<i>/path/to/ksp-annotated.txt</i></dt> 

</dl><h2>DESCRIPTION</h2>
<p>CA Fire and Forget is a script that helps you in keysigning. It takes a list of keyids on the command line, fetches them from a keyserver and calls GnuPG so that you can sign it. It then mails each key to all its email addresses - only including the one UID that we send to in each mail, pruned from all but self sigs and sigs done by you. The mailed key is encrypted with itself as a means to verify that key belongs to the recipient.</p>
<p>The list of keys to sign can also be provided through caff's standard input, as <b>gpgparticipants</b>(1) formatted content. Only keys for which both the &quot;Fingerprint OK&quot; and &quot;ID OK&quot; boxes are ticked (i.e., marked with an &quot;x&quot;) are considered for signing. Furthermore, the input header must include at least one checksum line, and all checksum boxes must be marked as verified (with an &quot;x&quot;).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-e</b>, <b>--export-old</b></dt> 
<dd>Export old signatures. Default is to ask the user for each old signature.</dd> 
<dt><b>-E</b>, <b>--no-export-old</b></dt> 
<dd>Do not export old signatures. Default is to ask the user for each old signature.</dd> 
<dt><b>-m</b>, <b>--mail</b> <i>yes|ask-yes|ask-no|no</i></dt> 
<dd>Whether to send mail after signing. Default is to ask, for each uid, with a default value of yes.</dd> 
<dt><b>-R</b>, <b>--no-download</b></dt> 
<dd>Do not retrieve the key to be signed from a keyserver.</dd> 
<dt><b>-S</b>, <b>--no-sign</b></dt> 
<dd>Do not sign the keys.</dd> 
<dt><b>-u</b> <i>yourkeyid</i>, <b>--local-user</b> <i>yourkeyid</i></dt> 
<dd>Select the key that is used for signing, in case you have more than one key. To sign with multiple keys at once, separate multiple keyids by comma. This option requires the key(s) to be defined through the keyid variable in the configuration file.</dd> 
<dt><b>--key-file</b> <i>file</i></dt> 
<dd>Import keys from file. Can be supplied more than once.</dd> 
<dt><b>--keys-from-gnupg</b></dt> 
<dd>Try to import keys from your standard GnuPG keyrings.</dd> 
<dt><b>--debug</b></dt> 
<dd>Enable debug messages.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><i>HOME</i></dt> 
<dd>The default home directory.</dd> 
<dt><i>GNUPGBIN</i></dt> 
<dd>The gpg binary. Default: &quot;gpg&quot;.</dd> 
<dt><i>GNUPGHOME</i></dt> 
<dd>The default working directory for gpg. Default: &quot;$HOME/.gnupg&quot;.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>$HOME/.caffrc - configuration file</dt> 
 
<dt>$HOME/.caff/keys/yyyy-mm-dd/ - processed keys</dt> 
 
<dt>$HOME/.caff/gnupghome/ - caff's working directory for gpg</dt> 
 
<dt>$HOME/.caff/gnupghome/gpg.conf - gpg configuration (see <b>NOTES</b> below)</dt> 
<dd>useful options include use-agent, keyserver, keyserver-options, default-cert-level, etc.</dd>
</dl> <h2>CONFIGURATION FILE OPTIONS</h2>
<p>The configuration file is a perl script that sets values in the hash <b>%CONFIG</b><b></b>. The file is generated when it does not exist.</p>
<p>Example:</p>

<pre>        $CONFIG{'owner'} = q{Peter Palfrader};
        $CONFIG{'email'} = q{peter@palfrader.org};
        $CONFIG{'keyid'} = [ qw{DE7AAF6E94C09C7F 62AF4031C82E0039} ];
</pre> <h3>Required basic settings</h3>
<dl> 
<dt><b>owner</b> [string]</dt> 
<dd>Your name. <b>REQUIRED</b>.</dd> 
<dt><b>email</b> [string]</dt> 
<dd>Your email address, used in From: lines. <b>REQUIRED</b>.</dd> 
<dt><b>keyid</b> [list of keyids]</dt> 
<dd>A list of your keys. This is used to determine which signatures to keep in the pruning step. If you select a key using <b>-u</b> it has to be in this list. <b>REQUIRED</b>.</dd>
</dl> <h3>General settings</h3>
<dl> 
<dt><b>caffhome</b> [string]</dt> 
<dd>Base directory for the files caff stores. Default: <b>$HOME</b><b>/.caff/</b>.</dd> 
<dt><b>colors</b> [hash]</dt> 
<dd>How to color output messages. See the &quot;Term::ANSIColor&quot; documentation for the list of supported colors; colored output can be disabled by setting this option to an empty hash <b>{}</b>. Default:  <pre>        { error =&gt; 'bold bright_red'
        , warn =&gt; 'bright_red'
        , notice =&gt; 'bold'
        , info =&gt; ''
        , success =&gt; 'green' # used in combination with 'notice' and 'info'
        , fail =&gt; 'yellow'   # used in combination with 'notice' and 'info'
        }
    </pre> </dd>
</dl> <h3>GnuPG settings</h3>
<dl> 
<dt><b>gpg</b> [string]</dt> 
<dd>Path to the GnuPG binary. Default: The value of the <i>GNUPGBIN</i> environment variable if set, otherwise &quot;gpg&quot;.</dd> 
<dt><b>secret-keyring</b> [string]</dt> 
<dd>Path to your secret keyring (GnuPG &lt; 2.1), or to the GnuPGHOME of the agent managing the secret key material (GnuPG &gt;= 2.1). Default: <b>$HOME</b><b>/.gnupg/secring.gpg</b>. If the value is not a directory with GnuPG &gt;= 2.1, the parent directory (i.e., <b></b><b>$HOME</b><b>/.gnupg</b> by default) is considered instead.</dd> 
<dt><b>also-encrypt-to</b> [keyid, or list of keyids]</dt> 
<dd>Additional keyids to encrypt messages to. Default: none.</dd> 
<dt><b>gpg-sign-type</b> [string]</dt> 
<dd>The prefix to the &quot;sign&quot; command used to make the signature from gpg's shell. Can be set to a mix of &quot;l&quot; (local), &quot;nr&quot; (non-revocable) or &quot;t&quot; (trust) to make a signature of the given type. See <b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1) for details. Default: &quot;&quot; (i.e., make a regular, exportable, signature).</dd> 
<dt><b>gpg-sign-args</b> [string]</dt> 
<dd>Additional commands to pass to gpg after the &quot;sign&quot; command. Default: none.</dd>
</dl> <h3>Key import settings</h3>
<dl> 
<dt><b>no-download</b> [boolean]</dt> 
<dd>If true, then skip the step of fetching keys from the keyserver. Default: <b>0</b>.</dd> 
<dt><b>key-files</b> [list of files]</dt> 
<dd>A list of files containing keys to be imported.</dd>
</dl> <h3>Signing settings</h3>
<dl> 
<dt><b>no-sign</b> [boolean]</dt> 
<dd>If true, then skip the signing step. Default: <b>0</b>.</dd> 
<dt><b>ask-sign</b> [boolean]</dt> 
<dd>If true, then pause before continuing to the signing step. This is useful for offline signing. Default: <b>0</b>.</dd> 
<dt><b>export-sig-age</b> [seconds]</dt> 
<dd>Don't export UIDs by default, on which your latest signature is older than this age. Default: <b>24*60*60</b> (i.e. one day).</dd> 
<dt><b>local-user</b> [keyid, or list of keyids]</dt> 
<dd>Select the key that is used for signing, in case you have more than one key. With multiple keyids, sign with each key in turn.</dd> 
<dt><b>also-lsign-in-gnupghome</b> [auto|ask|no]</dt> 
<dd>Whether to locally sign the UIDs in the user's GnuPGHOME, in addition to caff's signatures in its own GnuPGHOME. Such signatures are not exportable. This can be useful when the recipient forgets to upload the signatures caff sent (or if they are non-exportable as well), as it gives a way to keep track of which UIDs were verified. However, note that local signatures will not be deleted once the recipient does the upload and the signer refreshes her keyring. <p>If the value is not <i>no</i> and if <b>gpg-sign-type</b> contains &quot;l&quot;, each (local) signature is merely exported from caff's own GnuPGHOME to the user's. Otherwise, if the value is <i>auto</i>, each UID signed in caff's own GnuPGHOME gets automatically locally signed in the user's, using the same certification level; this requires a working <b><a href="/docs/linux/man/1-gpg-agent/">gpg-agent</a></b>(1). If <i>ask</i>, the user is prompted for which UIDs to locally sign. Default: <b>no</b>.</p> </dd> 
<dt><b>show-photos</b> [boolean]</dt> 
<dd>If true, then before signing a key gpg will display the photos attached to it, if any. (The photo viewer can be specified with a &quot;photo-viewer&quot; option in caff's GnuPGHOME.) Default: <b>0</b>.</dd>
</dl> <h3>Mail settings</h3>
<dl> 
<dt><b>mail</b> [yes|ask-yes|ask-no|no]</dt> 
<dd>Whether to send mails. This is a quad-option, with which you can set the behaviour: yes always sends, no never sends; ask-yes and ask-no asks, for each uid, with according defaults for the question. Default: <b>ask-yes</b>. <p>In any case, the messages are also written to $CONFIG{'caffhome'}/keys/</p> </dd> 
<dt><b>mail-cant-encrypt</b> [yes|ask-yes|ask-no|no]</dt> 
<dd>The value of this option is considered instead of that of <b>mail</b> for recipient keys without encryption capability. Default to the value of <b>mail</b>.</dd> 
<dt><b>mail-subject</b> [string]</dt> 
<dd>Sets the value of the &quot;Subject:&quot; header field. %k will be expanded to the long key ID of the signed key. Default: &quot;Your signed PGP key 0x%k&quot;.</dd> 
<dt><b>mail-template</b> [string]</dt> 
<dd>Email template which is used as the body text for the email sent out instead of the default text if specified. The following perl variables can be used in the template:</dd>
</dl> <dl> 
<dt><b>{owner}</b> [string]</dt> 
<dd>Your name as specified in the <b>owner</b> setting.</dd> 
<dt><b>{key}</b> [string]</dt> 
<dd>The keyid of the key you signed.</dd> 
<dt><b>{@uids}</b> [array]</dt> 
<dd>The UIDs for which signatures are included in the mail.</dd>
</dl> <p>Note that you should probably customize the template if you intend to send non-exportable signatures (i.e., if <b>gpg-sign-type</b> contains &quot;l&quot;), as uploading such signatures doesn't make sense, and they require the import option &quot;import-local-sigs&quot; which isn't set by default.</p> <dl> 
<dt><b>reply-to</b> [string]</dt> 
<dd>Add a Reply-To: header to messages sent. Default: none.</dd> 
<dt><b>bcc</b> [string]</dt> 
<dd>Address to send blind carbon copies to when sending mail. Default: none.</dd> 
<dt><b>mailer-send</b> [array]</dt> 
<dd>Parameters to pass to Mail::Mailer. Default: none. Setting this option is strongly discouraged: fix your local MTA instead. <p>This could for example be</p>  <pre>        $CONFIG{'mailer-send'} =  [ 'smtp', Server =&gt; 'mail.server', Auth =&gt; ['user', 'pass'] ];
    </pre> <p>to use the perl SMTP client, or</p>  <pre>        $CONFIG{'mailer-send'} =  [ 'sendmail', '-f', $CONFIG{'email'}, '-it' ];
    </pre> <p>to pass arguments to the sendmail program. To specify a sendmail binary you can set the &quot;PERL_MAILERS&quot; environment variable as follows:</p>  <pre>    $ENV{'PERL_MAILERS'} = 'sendmail:/path/to/sendmail_compatible_mta';
    </pre> <p>For more information see <b>Mail::Mailer</b>(3pm).</p> </dd>
</dl> <h2>NOTES</h2>
<p>As noted above caff uses its own GnuPGHOME and GnuPG configuration file. In fact it only needs its own keyring for the signing work, but it would be unsafe to reuse the same GnuPG configuration file because the user could have set an option in $HOME/.gnupg/gpg.conf which would break caff.</p>
<p>Therefore the GnuPG options that are intended to be used with caff, such as &quot;keyserver&quot; or &quot;cert-digest-algo&quot;, need to be placed in $HOME/.caff/gnupghome/gpg.conf instead. If this file does not exist, the GnuPG options found in $HOME/.gnupg/gpg.conf that are known to be safe (and useful) for caff, are passed to <b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1) as command-line options.</p> <h2>AUTHORS</h2>
<dl> 
<dt>Peter Palfrader &lt;peter@palfrader.org&gt;</dt> 
 
<dt>Christoph Berg &lt;cb@df7cb.de&gt;</dt> 
 
<dt>Guilhem Moulin &lt;guilhem@debian.org&gt;</dt> 

</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1), <b>pgp-clean</b>(1), /usr/share/doc/signing-party/caff/</p>
