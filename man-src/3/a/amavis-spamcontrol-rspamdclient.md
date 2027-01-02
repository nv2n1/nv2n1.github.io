---
title: "Amavis::SpamControl::RspamdClient(3)"
name: "amavis-spamcontrol-rspamdclient"
section: "3"
letter: "a"
url: "/docs/linux/man/3-amavis-spamcontrol-rspamdclient/"
description: "Amavis::SpamControl::RspamdClient"
---

<h2>Amavis extension module to use Rspamd as a spam checker</h2>
<p>Copyright (c) 2019 Ralph Seichter, partially based on the SpamdClient extension. Released under GNU General Public License; see Amavis LICENSE file for details.</p> <h3>Example configuration #1 (local Rspamd)</h3>
<pre>  # Rspamd running on the same machine as Amavis. Default URL
  # is http://127.0.0.1:11333/checkv2 , matching Rspamd's
  # &quot;normal&quot; worker defaults.
  @spam_scanners = ( [
      'Local Rspamd', 'Amavis::SpamControl::RspamdClient',
      # Adjust scores according to Rspamd's &quot;required score&quot;
      # setting (defaults to 15). Scores reported by Rspamd
      # will be multiplied with this factor. The following
      # adjusts Rspamd scores to SpamAssassin scores. While
      # this setting is technically optional, not adjusting
      # scores is prone to cause headaches.
      score_factor =&gt; $sa_tag2_level_deflt / 15.0,
      # MTA name is used to assess validity of existing
      # Authentication-Results headers, e.g. if DKIM/DMARC
      # validation has already happened.
      mta_name =&gt; 'mail.example.com',
  ] );
</pre> <h3>Example configuration #2 (remote Rspamd)</h3>
<pre>  # Rspamd running behind HTTPS-capable proxy using basic
  # authentication to control access.
  @spam_scanners = ( [
      'Remote Rspamd', 'Amavis::SpamControl::RspamdClient',
      url =&gt; 'https://rspamd-proxy.example.com/checkv2',
      # Response timeout in seconds. Default is 60, matching
      # Rspamd's standard config for the &quot;normal&quot; worker.
      timeout =&gt; 42,
      # SSL-options and -credentials passed to LWP::UserAgent,
      # see https://metacpan.org/pod/LWP::UserAgent . Default:
      # ssl_opts =&gt; { verify_hostname =&gt; 1 },
      credentials =&gt; {
          # The following &lt;host&gt;:&lt;port&gt; must match the 'url'
          # defined above or credentials won't be transmitted.
          netloc =&gt; 'rspamd-proxy.example.com:443',
          # Remote authentication realm
          realm =&gt; 'Rspamd restricted access',
          username =&gt; 'Marco',
          password =&gt; 'Polo',
      },
      # Don't scan messages remotely if the body size extends
      # the following limit (optional setting).
      mail_body_size_limit =&gt; 32 * 1024,
      score_factor =&gt; $sa_tag2_level_deflt / 15.0,
      mta_name =&gt; 'mail.example.com',
  ] );
</pre> <h3>Requirements</h3>
<p>In addition to Amavis' core requirements, this extension needs the following additional Perl modules:</p>

<pre>  JSON
  HTTP::Message
  LWP::UserAgent
  LWP::Protocol::https
  Net::SSLeay
</pre>
<p>Should your host OS not provide the necessary packages, these modules can be obtained via https://www.cpan.org .</p>
