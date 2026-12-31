---
title: "perl-nocem(8)"
name: "perl-nocem"
section: "8"
letter: "p"
url: "/docs/linux/man/8-perl-nocem/"
description: "perl-nocem – A NoCeM-on-spool implementation for INN 2.x"
---

<p>perl-nocem – A NoCeM-on-spool implementation for INN 2.x</p> <h2>SYNOPSIS</h2>
<pre><code>perl-nocem [-hlu] [-b directory] [-c filename] [-g command] [-G command] [-i filename] [-k keyring] [-v level]</code></pre><h2>DESCRIPTION</h2>
<p>NoCeM, which is pronounced <i>No See 'Em</i>, is a protocol enabling authenticated third-parties to issue notices which can be used to cancel unwanted articles (like spam and articles in moderated newsgroups which were not approved by their moderators). It can also be used by readers as a <i>third-party killfile</i>. It is intended to eventually replace the protocol for third-party cancel messages which can too easily be forged as cancel messages are not authenticated, contrary to NoCeM notices.</p>
<p><b>perl-nocem</b> processes third-party, PGP-signed article cancellation notices. It is possible to honour a selective set of NoCeM notices, and not all of them. You can configure in <i>nocem.ctl</i> in <i>pathetc</i> the list of NoCeM issuers you trust and add the corresponding public PGP keys to your NoCeM keyring (by default, no PGP keys are installed, so nobody is trusted). It is up to you to decide whether you wish to honour their notices, depending on the criteria they use. You are encouraged to regularly have a look at the official NoCeM Registry &lt;https://rosalind.home.xs4all.nl/nocemreg/nocemreg.html&gt; to check for possible new NoCeM issuers to add and see an overview of their policy. The daily summary of NoCeM messages sent &lt;https://www.novabbs.com/SEARCH/search_nocem.php?stats=daily&gt; may also be useful.</p>
<p><b>perl-nocem</b> expects either storage tokens or file names on its standard input. It will then read and process the corresponding article. It appends all status messages to <i>perl-nocem.log</i> in <i>pathlog</i> if the syslog facility is not available or the <b>-l</b> flag is explicitly used; otherwise, the syslog facility is used in which case status messages are appended to a file usually named <i>news.notice</i> in <i>pathlog</i>. (Some logs will be written only if debug level is set up to be logged via syslog.)</p> <h2>CONFIGURATION</h2>
<p>Processing NoCeM notices is easy to set up:</p>
<dl> 
<dt>1.</dt> 
<dd>If not already done, install GnuPG, or an equivalent implementation of the OpenPGP standard, to be able to verify the signature of NoCeM messages. It will provide the <b>gpg</b> and <b>gpgv</b> programs. If GnuPG was already installed when INN was configured, then the paths to these programs were taken into account. Otherwise, you can use the <b>-g</b> and <b>-G</b> flags to set (or even override) the commands <b>perl-nocem</b> will use to run these programs. <p>All still active NoCeM issuers use rather modern PGP keys accepted by both GnuPG 1.x and 2.x versions. It is no longer needed to explicitly use <b>gpg1</b> to process NoCeM notices.</p> </dd> 
<dt>2.</dt> 
<dd>Import the public keys of the NoCeM issuers you trust in order to check the authenticity of their notices. You can run the following command:  <pre>    gpg --no-default-keyring --allow-non-selfsigned-uid \
        --primary-keyring &lt;pathetc&gt;/pgp/ncmring.gpg --no-options \
        --no-permission-warning --batch --import &lt;key-file&gt;
    chmod 644 &lt;pathetc&gt;/pgp/ncmring.gpg
    </pre> <p>where &lt;pathetc&gt; is the value of the <i>pathetc</i> parameter set in <i>inn.conf</i> and &lt;key-file&gt; the file containing the public key(s) to import. The keyring is located in <i>&lt;pathetc&gt;/pgp/ncmring.gpg</i> by default; you only have to create the directory <i>&lt;pathetc&gt;/pgp</i> before using <b>gpg</b> (it will automatically generate the <i>ncmring.gpg</i> file) and make sure the news user can read this file, once generated. You can use another location and file name for the keyring, and then run <b>perl-nocem</b> with the <b>-k</b> flag.</p> <p>The public keys of NoCeM issuers can be found in the web site of The NoCeM Registry &lt;https://rosalind.home.xs4all.nl/nocemreg/nocemreg.html&gt; where you can even download a unique file which contains all the public keys.</p> </dd> 
<dt>3.</dt> 
<dd>Create or update the <i>nocem.ctl</i> configuration file in <i>pathetc</i> to indicate the NoCeM issuers and the types of notices you want to follow. This permission file contains lines like:  <pre>    bleachbot@httrack.com:spam,site
    pgpmoose@killfile.org:pgpmoose-forged-moderation
    </pre> <p>This will remove all articles for which the issuer (first part of the line, before the colon &quot;:&quot;) has issued NoCeM notices of a type present in the comma-separated list of types specified after the colon (using &quot;*&quot; is possible, and means that all types are accepted).</p> <p>Blank lines and lines beginning with a hash sign (&quot;#&quot;) are ignored. Case is insensitive. Any entry with no corresponding public PGP key in the keyring will be skipped.</p> <p>You will also find information about the issuers on the web site of <i>The</i> <i>NoCeM Registry</i>. Note that INN is shipped with an up-to-date <i>nocem.ctl</i> file already configured with the current NoCeM issuers. (Only the public PGP keys installed at the previous step are not included, so as to leave you the choice of whom to trust, and download the most recent ones, in case they have changed.)</p> </dd> 
<dt>4.</dt> 
<dd>Add to the <i>newsfeeds</i> file in <i>pathetc</i> an entry like this one in order to feed <b>perl-nocem</b> with the NoCeM messages (cross)posted to news.lists.filters, the global newsgroup where notices should be sent:  <pre>    nocem!\
        :!*,news.lists.filters\
        :Tc,Wf,Ap:&lt;pathbin&gt;/perl-nocem
    </pre> <p>with the correct path to <b>perl-nocem</b>, located in &lt;pathbin&gt;, and any optional flag you want to use. Then, run &quot;inncheck&quot; to ensure the syntax of the modified <i>newsfeeds</i> file is correct, and reload it (via &quot;ctlinnd reload newsfeeds 'NoCeM channel feed'&quot;).</p> <p>Note that you should at least carry news.lists.filters on your news server (or other newsgroups where NoCeM notices are sent) if you wish to process them.</p> </dd> 
<dt>5.</dt> 
<dd>Everything should now work. However, do not hesitate to manually test <b>perl-nocem</b> with a NoCeM message, using either:  <pre>    grephistory '&lt;Message-ID&gt;' | perl-nocem -l -v 2
    echo '/path/to/a/nocem/message' | perl-nocem -l -v 2
    </pre> <p><b>perl-nocem</b> expects either storage tokens or file names on its standard input (<b>grephistory</b> returns the storage token of an article identified by its Message-ID).</p> <p>Check the logs of that test in <i>perl-nocem.log</i> in <i>pathlog</i>.</p> <p>You can also check the list of installed PGP public keys with the following command, adapted to the location of the NoCeM keyring:</p>  <pre>    gpg --no-default-keyring --list-keys \
        --primary-keyring &lt;pathetc&gt;/pgp/ncmring.gpg
    </pre> </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b> <i>directory</i></dt> 
<dd>Back up cancelled articles into files in <i>directory</i>. The directory should exist and be writable by the news user. Files are named <i>issuer%type</i>, and contain the articles actually removed from your news spool by the given NoCeM issuer for the given type of NoCeM notices. Cancelled articles which are not stored in your news spool when the notice is processed cannot be backed up. <p>This flag is primarily meant for auditing possible false positives. As the backups are not automatically purged, you should prune them from time to time after having inspected their contents.</p> </dd> 
<dt><b>-c</b> <i>filename</i></dt> 
<dd>By default, <b>perl-nocem</b> reads a configuration file named <i>nocem.ctl</i> in <i>pathetc</i>. This flag permits reading another configuration file, specified with an absolute path.</dd> 
<dt><b>-g</b> <i>command</i></dt> 
<dd>By default, <b>perl-nocem</b> runs the <a href="/docs/linux/man/1-gpg/">gpg</a>(1) binary whose path was determined when INN was configured. If GnuPG wasn't installed at that time, or if you want to use another program, this flag will be helpful. Please ensure that at least an equivalent of the default options given to <b>gpg</b> is present in <i>command</i>; otherwise, <b>perl-nocem</b> may malfunction. <p>Assuming &quot;/bin/gpg&quot; corresponds to the <b>gpg</b> binary, the default is:</p>  <pre>    -g &quot;/bin/gpg --status-fd=1 --verify --allow-weak-digest-algos&quot;
    </pre> </dd> 
<dt><b>-G</b> <i>command</i></dt> 
<dd>By default, <b>perl-nocem</b> runs the <a href="/docs/linux/man/1-gpgv/">gpgv</a>(1) binary whose path was determined when INN was configured. If GnuPG wasn't installed at that time, or if you want to use another program, this flag will be helpful. Please ensure that at least an equivalent of the default option given to <b>gpgv</b> is present in <i>command</i>; otherwise, <b>perl-nocem</b> may malfunction. <p>Assuming &quot;/bin/gpgv&quot; corresponds to the <b>gpgv</b> binary, the default is:</p>  <pre>    -G &quot;/bin/gpgv --status-fd=1&quot;
    </pre> <p>Note that <b>gpg</b> will be preferentially used over <b>gpgv</b> when both are available, unless <b>-g</b> is given an empty string.</p> </dd> 
<dt><b>-h</b></dt> 
<dd>Print to standard output a usage message and exit.</dd> 
<dt><b>-i</b> <i>filename</i></dt> 
<dd>When this flag is used, <b>perl-nocem</b> includes an external Perl script named <i>filename</i>, specified with an absolute path. It permits loading a &quot;local_want_cancel_id&quot; function with local rules to fine-tune within a NoCeM notice which articles get cancelled. All the articles present in a NoCeM notice are otherwise cancelled by default. <p>This function is called for every article in the notice and has access to several variables: the Message-ID &quot;$msgid&quot; of the NoCeM message, the Message-ID &quot;$artid&quot; of the article to cancel, the comma-separated list of newsgroups &quot;$groups&quot; to which the article to cancel was posted, the hash reference &quot;$hdrs&quot; to the pseudo header fields of the NoCeM notice, in lowercase value. The article is kept if the function returns &quot;0&quot;, and cancelled otherwise.</p> <p>Here is an illustration of what this function can do, when defined in <i>filename</i> and the <b>-i</b> flag is used:</p>  <pre>    sub local_want_cancel_id {
        my ($msgid, $artid, $groups, $hdrs) = @_;
        my $carried = 0;
        # Walk through the newsgroups the article was posted to.
        foreach my $group (split(/,/, $groups)) {
            # Keep it if posted to news.software.nntp.
            return 0 if $group eq &quot;news.software.nntp&quot;;
            # Keep it if posted to fr.* and the issuer is &quot;john&quot;.
            return 0
              if $group =~ /^fr\./ and $hdrs-&gt;{issuer} eq &quot;john&quot;;
            # The article has been posted to at least a newsgroup
            # in the fr.* or news.* hierarchy.  You may use here
            # a regular expression corresponding to the newsgroups
            # pattern you ask your feeds to send you.
            $carried = 1 if $group =~ /^(fr|news)\./;
        }
        # In case the server only carries fr.* and news.*, this
        # rule permits discarding NoCeM notices related to
        # newsgroups not carried by the server, and therefore
        # neither treating nor remembering in the history file
        # Message-IDs of articles which won't reach the server.
        return 0 if not $carried;
        # Keep it if only posted to news.admin.net-abuse.usenet
        # and the type of the notice is &quot;spam&quot;.
        return 0
          if $groups eq &quot;news.admin.net-abuse.usenet&quot;
          and $hdrs-&gt;{type} eq &quot;spam&quot;;
        # Cancel it!
        return 1;
    }
    </pre> <p>If any syntax problem occurs when Perl loads the function, <b>perl-nocem</b> will die and report the reason in the logs. You'll then have to fix the function.</p> </dd> 
<dt><b>-k</b> <i>keyring</i></dt> 
<dd>By default, <b>perl-nocem</b> verifies the signatures of NoCeM messages with the PGP public keys present in a keyring named <i>ncmring.gpg</i> in the <i>pathetc</i>/pgp directory. This flag permits using another keyring, specified with an absolute path. <p>A <b>--keyring=</b> flag with the <i>keyring</i> value is then passed to the <a href="/docs/linux/man/1-gpg/">gpg</a>(1) and <a href="/docs/linux/man/1-gpgv/">gpgv</a>(1) commands unless <i>keyring</i> is an empty string.</p> </dd> 
<dt><b>-l</b></dt> 
<dd>By default, <b>perl-nocem</b> sends logs to <a href="/docs/linux/man/3-syslog/">syslog</a>(3). In case the syslog facility is not available or this flag is used, logs are sent to <i>perl-nocem.log</i> in <i>pathlog</i>. Error log level will still additionally be sent to syslog if available.</dd> 
<dt><b>-u</b></dt> 
<dd>By default, <b>innreport</b> will show unprocessed NoCeM notices in daily reports it generates. When this flag is used, issuers or types of notices not configured in <i>nocem.ctl</i> will still be mentioned in the logs but the corresponding log lines will not be parsed by <b>innreport</b>.</dd> 
<dt><b>-v</b> <i>level</i></dt> 
<dd>Increase log verbosity to that <i>level</i>, from 1 to 3. Default is &quot;1&quot;.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>pathbin</i>/perl-nocem</dt> 
<dd>The Perl script itself used to process NoCeM messages.</dd> 
<dt><i>pathetc</i>/nocem.ctl</dt> 
<dd>The configuration file which specifies the NoCeM notices to be processed. Another file can be specified with the <b>-c</b> flag.</dd> 
<dt><i>pathetc</i>/pgp/ncmring.gpg</dt> 
<dd>The keyring which contains the public keys of trusted NoCeM issuers. Another file can be specified with the <b>-k</b> flag.</dd> 
<dt><i>pathlog</i>/perl-nocem.log</dt> 
<dd>The log file used when the syslog facility is not available or the <b>-l</b> flag is used.</dd>
</dl> <h2>NOTES</h2>
<p>The accuracy of the newsgroups following the Message-IDs to cancel in the NoCeM body is not checked, nor is the Newsgroups pseudo header field if present. Well, as we already trust the issuer of the notice about the Message-IDs he marks as spam, let's also be confident about the listed newsgroups.</p> <h2>HISTORY</h2>
<p>Copyright 2000 by Miquel van Smoorenburg &lt;miquels@cistron.nl&gt;.</p>
<p>Copyright 2001 by Marco d'Itri &lt;md@linux.it&gt;.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-gpg/">gpg</a>(1), <a href="/docs/linux/man/1-gpgv/">gpgv</a>(1), <a href="/docs/linux/man/1-grephistory/">grephistory</a>(1), <a href="/docs/linux/man/5-inn-conf/">inn.conf</a>(5), <a href="/docs/linux/man/8-innreport/">innreport</a>(8), <a href="/docs/linux/man/5-newsfeeds/">newsfeeds</a>(5), pgp(1).</p>
