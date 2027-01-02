---
title: "csaf-rolie(1)"
name: "csaf-rolie"
section: "1"
letter: "c"
url: "/docs/linux/man/1-csaf-rolie/"
description: "csaf-rolie – Build ROLIE (Resource-Oriented Lightweight Information Exchange) feed"
---

<p>csaf-rolie – Build ROLIE (Resource-Oriented Lightweight Information Exchange) feed</p> <h2>SYNOPSIS</h2>
<pre><code>    csaf-rolie --csaf DIRECTORY [--tlp-label STRING|--feed-id STRING|--feed-title STRING|--base-url URL|--output PATH]
    csaf-rolie [--help|--man|-v]
    Options:
      -c, --conf PATH     YAML config path
      -d, --csaf DIR      CSAF documents directory
          --output PATH   Feed output file path (default {csaf}/{feed-id}.json)
          --tlp-label     TLP (Traffic Light Protocol) label (default "WHITE")
          --base-url      Feed base URL (default "https://psirt.domain.tld/advisories/csaf")
          --feed-id       Feed ID (default "csaf-feed-tlp-{tlp-label}")
          --feed-title    Feed title (default "CSAF feed (TLP:{tlp-label})")
          --stdout        Write ROLIE feed in STDOUT
          --verbose       Print verbose messages
          --test          Test the configuration and exit
          --help          Brief help message
          --man           Full documentation
      -v, --version       Print version</code></pre><h2>DESCRIPTION</h2>
<p>&quot;csaf-rolie&quot; build a ROLIE (Resource-Oriented Lightweight Information Exchange) feed using the CSAF documents.</p>
<p>&lt;https://docs.oasis-open.org/csaf/csaf/v2.0/os/csaf-v2.0-os.html&gt;</p>
<p>The Resource Oriented Lightweight Information Exchange (ROLIE) is standard (RFC-8322) for exchanging security automation information between two machines, or between a machine and a human operator.</p>
<p>&lt;https://tools.ietf.org/html/rfc8322&gt;</p> <h2>EXAMPLES</h2> <h3>Create a new ROLIE feed</h3>
<pre>    $ csaf-rolie --csaf /var/www/html/advisories/csaf \
                 --base-url https://security.acme.tld/advisories/csaf \
                 --feed-title &quot;ACME CSAF feed (TLP:WHITE)&quot; \
                 --verbose
    CSAF directory : /var/www/html/advisories/csaf
    TLP label      : WHITE
    Base URL       : https://security.acme.tld/advisories/csaf
    Feed ID        : csaf-feed-tlp-white
    Feed title     : CSAF feed (TLP:WHITE)
    Feed filename  : csaf-feed-tlp-white.json
    Output file    : /var/www/html/advisories/csaf/csaf-feed-tlp-white.json
    [*] Add ACMESA-2024:0001 in ROLIE feed
    [*] Add ACMESA-2024:1337 in ROLIE feed
    [...]
    ROLIE feed saved in /var/www/html/advisories/csaf/csaf-feed-tlp-white.json
</pre> <h3>Create a new ROLIE feed using a config file</h3>
<p>Available config items:</p>
<dl> 
<dt>&quot;csaf&quot; CSAF documents directory</dt> 
 
<dt>&quot;output&quot; Feed output file path (default {csaf}/{feed-id}.json)</dt> 
 
<dt>&quot;tlp-label&quot; TLP (Traffic Light Protocol) label (default &quot;WHITE&quot;)</dt> 
 
<dt>&quot;base-url&quot; Feed base URL (default &quot;https://psirt.domain.tld/advisories/csaf&quot;)</dt> 
 
<dt>&quot;feed-id&quot; Feed ID (default &quot;csaf-feed-tlp-{tlp-label}&quot;)</dt> 
 
<dt>&quot;feed-title&quot; Feed title (default &quot;CSAF feed (TLP:{tlp-label})&quot;)</dt> 

</dl>
<p>ROLIE config file (<i>rolie.conf</i>):</p>

<pre>    ---
    csaf: /var/www/html/advisories/csaf
    base_url: https://security.acme.tld/advisories/csaf
    tlp_label: WHITE
    feed_id: acme-csaf-feed-tlp-white
    feed_title: ACME CSAF feed (TLP:WHITE)
</pre>
<p>Use <i>rolie.conf</i> with &quot;csaf-rolie&quot; command:</p>

<pre>    $ csaf-rolie --config /etc/csaf/rolie.conf
</pre>
<p>Schedule the refresh of ROLIE feed in crontab:</p>

<pre>    */2 * * * * csaf-rolie --config /etc/csaf/rolie.conf 2&gt; /dev/null
</pre> <h2>SEE ALSO</h2>
<p>csaf-validator</p> <h2>AUTHOR</h2>
<p>Giuseppe Di Terlizzi &lt;https://metacpan.org/author/gdt&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright © 2023-2025 Giuseppe Di Terlizzi &lt;https://metacpan.org/author/gdt&gt;</p>
<p>You may use and distribute this module according to the same terms that Perl is distributed under.</p>
