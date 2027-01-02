---
title: "LWP::Authen::OAuth2::ServiceProvider::Dwolla(3)"
name: "lwp-authen-oauth2-serviceprovider-dwolla"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lwp-authen-oauth2-serviceprovider-dwolla/"
description: "LWP::Authen::OAuth2::ServiceProvider::Dwolla – Access Dwolla API v2"
---

<p>LWP::Authen::OAuth2::ServiceProvider::Dwolla – Access Dwolla API v2</p> <h2>VERSION</h2>
<p>version 0.20</p> <h2>SYNOPSIS</h2>
<pre><code>  my $oauth_dwolla = LWP::Authen::OAuth2-&gt;new(
    # client_id/client_secret come from your Dwolla account, under API Keys in
    # Registered Applications
    client_id        =&gt; DWOLLA_APP_KEY,
    client_secret    =&gt; DWOLLA_APP_SECRET,
    service_provider =&gt; 'Dwolla',
    # $use_test = 1 to use uat.dwolla.com in your dev sandbox, for test transactions
    use_test_urls    =&gt; $use_test ? 1 : 0,
    redirect_uri     =&gt; 'http://my.host/dwolla_redirect_handler',
    # scope for reading funding sources and sending money; see Dwolla docs for other scopes
    scope            =&gt; 'Send|Funding',
  );
  # read user's list of funding sources
  my $account = $oauth_dwolla-&gt;access_token()-&gt;{'_links'}-&gt;{'account'}-&gt;{'href'};
  my $funding_sources = eval { $oauth_dwolla-&gt;make_api_call($account.'/funding-sources') };
  # get all verified bank accounts
  my @verified_sources = grep {
    $_-&gt;{'status'} eq 'verified' &amp;&amp; $_-&gt;{'type'} ne 'balance'
  } @{ $funding_sources-&gt;{'_embedded'}-&gt;{'funding-sources'} };
  # get user's Dwolla balance, if it has a positive balance
  my ($balance_source) = grep {
    $_-&gt;{'type'} eq 'balance'
  } @{ $funding_sources-&gt;{'_embedded'}-&gt;{'funding-sources'} };
  my $dwolla_balance = eval {
    $oauth_dwolla-&gt;make_api_call($balance_source-&gt;{'_links'}-&gt;{'with-available-balance'}-&gt;{'href'})
  };
  print 'Dwolla balance = '.$dwolla_balance-&gt;{'balance'}-&gt;{'value'}."\n";
  # send 100USD from first verified bank account to $recipient_account_id
  my $success = eval { $oauth2-&gt;make_api_call('/transfers', {
    _links =&gt; {
      destination =&gt; { href =&gt; $oauth2-&gt;api_url_base().'/accounts/'.$recipient_account_id },
      source      =&gt; { href =&gt; $verified_sources[0]-&gt;{'_links'}-&gt;{'account'}-&gt;{'href'} },
    },
    amount =&gt; { currency =&gt; 'USD', value =&gt; '100.00' },
  }) };
  # (to send via Dwolla balance, use $balance_source-&gt;{'_links'}-&gt;{'account'}-&gt;{'href'}
  # as source href instead)</code></pre><h2>REGISTERING</h2>
<p>First get a Dwolla account, by signing up at dwolla.com. Then create a new application via API Keys -&gt; Create an application. Set up the OAuth Redirect to match the &quot;redirect_uri&quot; in your LWP::Authen::OAuth2 object, and use the application's Key and Secret values in client_id and client_secret.</p>
<p>Full Dwolla API v2 docs can be found here:</p>
<p>&lt;https://docsv2.dwolla.com/&gt;, &lt;https://developers.dwolla.com/&gt;</p> <h2>AUTHOR</h2>
<p>Adi Fairbank, &quot;&lt;https://github.com/adifairbank&gt;&quot;</p> <h2>AUTHORS</h2>
<ul> <li>Ben Tilly, &lt;btilly at gmail.com&gt;</li> <li>Thomas Klausner &lt;domm@plix.at&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 - 2022 by Ben Tilly, Rent.com, Thomas Klausner.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
