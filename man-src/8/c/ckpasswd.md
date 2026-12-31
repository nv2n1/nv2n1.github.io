---
title: "ckpasswd(8)"
name: "ckpasswd"
section: "8"
letter: "c"
url: "/docs/linux/man/8-ckpasswd/"
description: "ckpasswd – nnrpd password authenticator"
---

<p>ckpasswd – nnrpd password authenticator</p> <h2>SYNOPSIS</h2>
<pre><code>ckpasswd [-gs] [-d database] [-f filename] [-u username -p password]</code></pre><h2>DESCRIPTION</h2>
<p><b>ckpasswd</b> is the basic password authenticator for <b>nnrpd</b>, suitable for being run from an auth stanza in <i>readers.conf</i>. See <a href="/docs/linux/man/5-readers-conf/">readers.conf</a>(5) for more information on how to configure an <b>nnrpd</b> authenticator.</p>
<p><b>ckpasswd</b> accepts a username and password from <b>nnrpd</b> and tells <a href="/docs/linux/man/8-nnrpd/">nnrpd</a>(8) whether that's the correct password for that username. By default, when given no arguments, it tries to check the password using PAM if support for PAM was found when INN was built. Failing that, it tries to check the password against the password field returned by <a href="/docs/linux/man/3-getpwnam/">getpwnam</a>(3). Note that these days most systems no longer make real passwords available via <a href="/docs/linux/man/3-getpwnam/">getpwnam</a>(3) (some still do if and only if the program calling <a href="/docs/linux/man/3-getpwnam/">getpwnam</a>(3) is running as root).</p>
<p>When using PAM, <b>ckpasswd</b> identifies itself as &quot;nnrpd&quot;, not as &quot;ckpasswd&quot;, and the PAM configuration must be set up accordingly. The details of PAM configuration are different on different operating systems (and even different Linux distributions); see &quot;EXAMPLES&quot; below for help getting started, and look for a <a href="/docs/linux/man/7-pam/">pam</a>(7) or pam.conf(4) manual page on your system.</p>
<p>When using any method other than PAM, <b>ckpasswd</b> expects all passwords to be stored encrypted by the system <a href="/docs/linux/man/3-crypt/">crypt</a>(3) function and calls <a href="/docs/linux/man/3-crypt/">crypt</a>(3) on the supplied password before comparing it to the expected password. Any password hashing algorithm supported by your libc or libcrypt can be used.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b> <i>database</i></dt> 
<dd>Read passwords from a database (ndbm, gdbm or dbm format depending on what your system has) rather than by using <a href="/docs/linux/man/3-getpwnam/">getpwnam</a>(3). <b>ckpasswd</b> expects <i>database</i>.dir and <i>database</i>.pag to exist and to be a database keyed by username with the encrypted passwords as the values. <p>While INN doesn't come with a program intended specifically to create such databases, on most systems it's fairly easy to write a Perl script to do so. Something like:</p>  <pre>    #!/usr/bin/perl
    use NDBM_File;
    use Fcntl;
    tie (%db, 'NDBM_File', '/path/to/database', O_RDWR|O_CREAT, 0640)
        or die &quot;Cannot open /path/to/database: $!\n&quot;;
    $| = 1;
    print &quot;Username: &quot;;
    my $user = &lt;STDIN&gt;;
    chomp $user;
    print &quot;Password: &quot;;
    my $passwd = &lt;STDIN&gt;;
    chomp $passwd;
    my @alphabet = ('.', '/', 0..9, 'A'..'Z', 'a'..'z');
    my $salt = join '', @alphabet[rand 64, rand 64];
    $db{$user} = crypt ($passwd, $salt);
    untie %db;
    </pre> <p>Note that this will echo back the password when typed; there are obvious improvements that could be made to this, but it should be a reasonable start. Sometimes a program like this will be available with the name <b>dbmpasswd</b>.</p> <p>This option will not be available on systems without ndbm, gdbm or dbm libraries.</p> </dd> 
<dt><b>-f</b> <i>filename</i></dt> 
<dd>Read passwords from the given file rather than using <a href="/docs/linux/man/3-getpwnam/">getpwnam</a>(3). Each line of the file should look something like:  <pre>    username:$5$Hlb2yXPd$2nOO/QR9P1mnRFr/i6L9ybxbgSDXd4UlatKqbcY4eoB
    joe:FCjOJnpOo50IE:Old weak hash algorithm used for Joe
    </pre> <p>Each line has at least two fields separated by a colon. The first field contains the username; the second field contains a password hashed with the <a href="/docs/linux/man/3-crypt/">crypt</a>(3) function. Additional colons and data may appear after the encrypted password; that data will be ignored by <b>ckpasswd</b>. Lines starting with a number sign (&quot;#&quot;) are ignored.</p> <p>INN does not come with a utility to create the encrypted passwords, but OpenSSL can do so and it's also a quick job with Perl (see the one-line example script below).</p> <p>A line in <i>filename</i> for the user &quot;user&quot; with the password &quot;pass&quot; would be &quot;user:&quot; followed with the output of the following command using SHA-256 as hashing scheme:</p>  <pre>    % openssl passwd -5 pass
    $5$UIhtJSBOaC0Ap3Vk$nbKgmykshoQ2HmvA3s/nI.X4uhhNHBKTYhBS3pYLjJ6
    </pre> <p>See the openssl-passwd(1) man page for the list of hashing schemes it can generate. You must take one that your system <a href="/docs/linux/man/3-crypt/">crypt</a>(3) function handles (type &quot;man 3 crypt&quot; or &quot;man 5 crypt&quot; to find the supported hashing schemes).</p> <p>In case OpenSSL is not installed on your server, you can also use the following Perl command which does the same job with SHA-256 (see details below to set &quot;YourSalt&quot; to an appropriate value; &quot;5&quot; is the prefix for SHA-256, which does not expect any parameters):</p>  <pre>    % perl -le 'print crypt(&quot;pass&quot;, q{$5$YourSalt$})'
    $5$YourSalt$V5hqwFg1nhKb5as6md9KTe5b2NyavsMS6dBYVKfp5W7
    </pre> <p>As Perl makes use of <a href="/docs/linux/man/3-crypt/">crypt</a>(3), you have access to all available hashing schemes on your systems. For instance, if yescript is supported, you can generate an encrypted password with an argument like &quot;$y$j9T$YourSalt$&quot; to Perl crypt function, where &quot;y&quot; is the prefix for yescript, &quot;j9T&quot; the parameters passed to <a href="/docs/linux/man/3-crypt_gensalt/">crypt_gensalt</a>(3) to generate the hashed password (these parameters control the yescript configuration, and correspond in this example to the &quot;YESCRYPT_DEFAULTS&quot; flag, the recommended flavor which has &quot;j&quot; value in 2023, with cost factor of 4096 as block count and 32 as block size) and &quot;YourSalt&quot; a string which should be chosen at random and different for each user. The syntax and optimal length of the salt depend on the hashing scheme (e.g. a length multiple of 4 for yescript) and cryptographic recommendations (e.g. at least 32 random bits in length, following NIST SP 800-63B recommendations in 2023).</p> <p>To put it in a nutshell, in the following command, you only have to change the password &quot;pass&quot; and the &quot;YourSalt&quot; random string, different for <b>each</b> user, and leave the rest of the command as-is:</p>  <pre>    % perl -le 'print crypt(&quot;pass&quot;, q{$y$j9T$YourSalt$})'
    $y$j9T$YourSalt$X4tB48vKNDT6mK0vNOc7ppKPWvEsyMg5LwoQfO50r2A
    </pre> <p>A random salt of 12 characters can be obtained with the following command (the result corresponds to 72 random bits as each character is selected in a 6-bit range of 64 possible characters):</p>  <pre>    % perl -le 'print join(&quot;&quot;,
          (&quot;.&quot;, &quot;/&quot;, 0..9, A..Z, a..z)[map {rand 64} (1..12)])'
    k2W/17eJu58r
    </pre> </dd> 
<dt><b>-g</b></dt> 
<dd>Attempt to look up system group corresponding to username and return a string like &quot;user@group&quot; to be matched against in <i>readers.conf</i>. This option is incompatible with the <b>-d</b> and <b>-f</b> options.</dd> 
<dt><b>-p</b> <i>password</i></dt> 
<dd>Use <i>password</i> as the password for authentication rather than reading a password using the <b>nnrpd</b> authenticator protocol. This option is useful only for testing your authentication system (particularly since it involves putting a password on the command line), and does not work when <b>ckpasswd</b> is run by <b>nnrpd</b>. If this option is given, <b>-u</b> must also be given.</dd> 
<dt><b>-s</b></dt> 
<dd>Check passwords against the result of <a href="/docs/linux/man/3-getspnam/">getspnam</a>(3) instead of <a href="/docs/linux/man/3-getpwnam/">getpwnam</a>(3). This function, on those systems that supports it, reads from <i>/etc/shadow</i> or similar more restricted files. If you want to check passwords supplied to <a href="/docs/linux/man/8-nnrpd/">nnrpd</a>(8) against system account passwords, you will probably have to use this option on most systems. <p>Most systems require special privileges to call <a href="/docs/linux/man/3-getspnam/">getspnam</a>(3), so in order to use this option you may need to make <b>ckpasswd</b> setgid to some group (like group &quot;shadow&quot;) or even setuid root. <b>ckpasswd</b> has not been specifically audited for such uses! It is, however, a very small program that you should be able to check by hand for security.</p> <p>This configuration is not recommended if it can be avoided, for serious security reasons. See &quot;SECURITY CONSIDERATIONS&quot; in <a href="/docs/linux/man/5-readers-conf/">readers.conf</a>(5) for discussion.</p> </dd> 
<dt><b>-u</b> <i>username</i></dt> 
<dd>Authenticate as <i>username</i>. This option is useful only for testing (so that you can test your authentication system easily) and does not work when <b>ckpasswd</b> is run by <b>nnrpd</b>. If this option is given, <b>-p</b> must also be given.</dd>
</dl> <h2>EXAMPLES</h2>
<p>See <a href="/docs/linux/man/5-readers-conf/">readers.conf</a>(5) for examples of <a href="/docs/linux/man/8-nnrpd/">nnrpd</a>(8) authentication configuration that uses <b>ckpasswd</b> to check passwords.</p>
<p>An example PAM configuration for <i>/etc/pam.conf</i> that tells <b>ckpasswd</b> to check usernames and passwords against system accounts is:</p>

<pre>    nnrpd auth    required pam_unix.so
    nnrpd account required pam_unix.so
</pre>
<p>Your system may want you to instead create a file named <i>nnrpd</i> in <i>/etc/pam.d</i> with lines like:</p>

<pre>    auth    required pam_unix.so
    account required pam_unix.so
</pre>
<p>This is only the simplest configuration. You may be able to include common shared files, and you may want to stack other modules, either to allow different authentication methods or to apply restrictions like lists of users who can't authenticate using <b>ckpasswd</b>. The best guide is the documentation for your system and the other PAM configurations you're already using.</p>
<p>To test to make sure that <b>ckpasswd</b> is working correctly, you can run it manually and then give it the username (prefixed with &quot;ClientAuthname:&quot;) and password (prefixed with &quot;ClientPassword:&quot;) on standard input. For example:</p>

<pre>    (echo 'ClientAuthname: test' ; echo 'ClientPassword: testing') \
        | ckpasswd -f /path/to/passwd/file
</pre>
<p>will check a username of &quot;test&quot; and a password of &quot;testing&quot; against the username and passwords stored in <i>/path/to/passwd/file</i>. On success, <b>ckpasswd</b> will print &quot;User:test&quot; and exit with status &quot;0&quot;. On failure, it will print some sort of error message and exit a non-zero status.</p> <h2>HISTORY</h2>
<p>Written by Russ Allbery &lt;eagle@eyrie.org&gt; for InterNetNews.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-crypt/">crypt</a>(3), <a href="/docs/linux/man/8-nnrpd/">nnrpd</a>(8), <a href="/docs/linux/man/7-pam/">pam</a>(7), <a href="/docs/linux/man/5-readers-conf/">readers.conf</a>(5).</p>
