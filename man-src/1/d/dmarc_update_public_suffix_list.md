---
title: "dmarc_update_public_suffix_list(1)"
name: "dmarc_update_public_suffix_list"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dmarc_update_public_suffix_list/"
description: "dmarc_update_public_suffix_list – command line tool to download updated public suffix list"
---

<p>dmarc_update_public_suffix_list – command line tool to download updated public suffix list</p> <h2>SYNOPSIS</h2>
<pre><code>  dmarc_update_public_suffix_list [ --option=value ]</code></pre><h2>DESCRIPTION</h2>
<p>Downloads a new Public Suffix List to the location specified by /etc/mail-dmarc.ini</p>
<p>The PSL is maintained by the Mozilla Foundation. It is updated a few times per month, you are requested to download no more than once per day.</p>
<p>The URL of the file is https://publicsuffix.org/list/effective_tld_names.dat More details can be found at https://publicsuffix.org/</p> <h3>Options</h3>
<pre>  dmarc_update_public_suffix_list [ --dryrun --help ]
    dryrun       - show what would be done without overwriting file
    random       - introduce a random delay to spread server load
                   intended for use when running from crontab
    config-file  - alternate config file path
    help         - print this syntax guide
</pre> <h2>EXAMPLES</h2>
<p>To check that a new file can be downloaded without error but not download the file:</p>

<pre>  dmarc_update_public_suffix_list --dryrun
</pre>
<p>To download a new Public Suffix List to the location specified my mail-dmarc.ini</p>

<pre>  dmarc_update_public_suffix_list
</pre> <h2>AUTHORS</h2>
<ul> <li>Matt Simerson &lt;msimerson@cpan.org&gt;</li> <li>Davide Migliavacca &lt;shari@cpan.org&gt;</li> <li>Marc Bradshaw &lt;marc@marcbradshaw.net&gt;</li>
</ul>
