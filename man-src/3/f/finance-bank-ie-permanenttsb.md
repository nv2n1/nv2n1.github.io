---
title: "Finance::Bank::IE::PermanentTSB(3)"
name: "finance-bank-ie-permanenttsb"
section: "3"
letter: "f"
url: "/docs/linux/man/3-finance-bank-ie-permanenttsb/"
description: "Finance::Bank::IE::PermanentTSB – Perl Interface to the PermanentTSB Open24 homebanking on <http://www.open24.ie>"
---

<p>Finance::Bank::IE::PermanentTSB – Perl Interface to the PermanentTSB Open24 homebanking on &lt;http://www.open24.ie&gt;</p> <h2>DESCRIPTION</h2>
<p>This is a set of functions that can be used in your Perl code to perform some operations with a Permanent TSB homebanking account.</p>
<p>Features:</p>
<ul> <li><b>account(s) balance</b>: retrieves the balance for all the accounts you have set up (current account, visa card, etc.)</li> <li><b>account(s) statement</b>: retrieves the statement for a particular account, in a range of date.</li> <li><b>mobile phone top-up</b> (to be implemented): top up your mobile phone!</li> <li><b>funds transfer</b> (to be implemented): transfer money between your accounts or third party accounts.</li>
</ul> <h2>CONSTANTS</h2>
<p>The constants below are used with the <b>account_statement()</b> function:</p>
<ul> <li>&quot;ALL&quot;: shortcut for (WITHDRAWAL and DEPOSIT);</li> <li>&quot;WITHDRAWAL&quot;: shows only the WITHDRAWALs;</li> <li>&quot;DEPOSIT&quot;: shows only the DEPOSITs;</li> <li>&quot;VISA_ACCOUNT&quot;: the account refers to a Visa Card;</li> <li>&quot;SWITCH_ACCOUNT&quot;: the account is a normal Current Account;</li>
</ul> <h2>METHODS / FUNCTIONS</h2>
<p>Every function in this module requires, as the first argument, a reference to an hash which contains the configuration:</p>

<pre>    my %config = (
        &quot;open24numba&quot; =&gt; &quot;your open24 number&quot;,
        &quot;password&quot; =&gt; &quot;your internet password&quot;,
        &quot;pan&quot; =&gt; &quot;your personal access number&quot;,
        &quot;debug&quot; =&gt; 1,
    );
</pre> <h3>&quot;$boolean = login($config_ref)&quot; - <b>private</b></h3>
<p><b>This is a private function used by other function within the module.</b> <b>You don't need to call it directly from you code!</b></p>
<p>This function performs the login. It takes just one required argument, which is an hash reference for the configuration. The function returns true (1) if success or undef for any other state. If debug =&gt; 1 then it will dump the html page on the current working directory. Please be aware that this has a security risk. The information will persist on your filesystem until you reboot your machine (and /var/tmp get clean at boot time).</p> <h3>&quot;set_pan_fields($config_ref)&quot; - <b>private</b></h3>
<p><b>This is a private function used by other function within the module.</b> <b>You don't need to call it directly from you code!</b></p>
<p>This is used for the second step of the login process. The web interface ask you to insert 3 of the 6 digits that form the PAN code. The PAN is a secret code that only the PermanentTSB customer knows. If your PAN code is 123234 and the web interface is asking for this:</p>
<dl> 
<dt>Digit no. 2:</dt> 
 
<dt>Digit no. 5:</dt> 
 
<dt>Digit no. 6:</dt> 

</dl>
<p>The function will fill out the form providing 2,3,4 respectively.</p>
<p>This function doesn't return anything.</p> <h3>&quot;@accounts_balance = check_balance($config_ref)&quot; - <b>public</b></h3>
<p>This function require the configuration hash reference as argument. It returns an reference to an array of hashes, one hash for each account. In case of error it return undef; Each hash has these keys:</p>
<ul> <li>'accname': account name, i.e. &quot;Switch Current A/C&quot;.</li> <li>'accno': account number. An integer representing the last 4 digits of the account.</li> <li>'accbal': account balance. In EURO.</li>
</ul>
<p>Here is an example:</p>

<pre>    $VAR1 = {
            'availbal' =&gt; 'euro amount',
            'accno' =&gt; '0223',
            'accbal' =&gt; 'euro amount',
            'accname' =&gt; 'Switch Current A/C'
            };
    $VAR2 = {
            'availbal' =&gt; 'euro amount',
            'accno' =&gt; '2337',
            'accbal' =&gt; 'euro amount',
            'accname' =&gt; 'Visa Card'
            };
</pre>
<p>The array can be printed using, for example, a foreach loop like this one:</p>

<pre>    foreach my $acc (@$balance) {
        printf (&quot;%s ending with %s: %s\n&quot;,
            $acc-&gt;{'accname'},
            $acc-&gt;{'accno'},
            $acc-&gt;{'accbal'}
        );
    }
</pre> <h3>&quot;@account_statement = account_statement($config_ref, $acc_type, $acc_no, $from, $to, [$type])&quot; - <b>public</b></h3>
<p>This function requires 4 mandatory arguments, the 5th is optional.</p>
<dl> 
<dt>1. <b></b><b>$config_ref</b><b></b>: the hash reference to the configuration</dt> 
 
<dt>2. <b></b><b>$acc_type</b><b></b>: this is a constant: can be VISA_ACCOUNT or SWITCH_ACCOUNT</dt> 
 
<dt>3. <b></b><b>$acc_no</b><b></b>: this is a 4 digits field representing the last 4 digits of the account number (or Visa card number)</dt> 
 
<dt>4. <b></b><b>$from</b><b></b>: from date, in format dd/mm/yyyy</dt> 
 
<dt>5. <b></b><b>$to</b><b></b>: to date, in format dd/mm/yyyy</dt> 
 
<dt>6. <b></b><b>$type</b><b></b> (optional): type of statement (optional). Default: ALL. It can be WITHDRAWAL, DEPOSIT or ALL.</dt> 

</dl>
<p>The function returns an reference to an array of hashes, one hash for each row of the statement. The array of hashes can be printed using, for example, a foreach loop like this one:</p>

<pre>    foreach my $row (@$statement) {
        printf(&quot;%s | %s | %s | %s \n&quot;,
            $row-&gt;{date},
            $row-&gt;{description},
            $row-&gt;{euro_amount},
            $row-&gt;{balance});
    }
</pre>
<p>Undef is returned in case of error;</p> <h2>INSTALLATION</h2>
<p>To install this module type the following:</p>

<pre>    perl Makefile.PL
    make
    make test
    make install
</pre> <h2>DEPENDENCIES</h2>
<p>This module requires these other modules and libraries:</p>

<pre>    WWW::Mechanize
    HTML::TokeParser
    Date::Calc
</pre> <h2>MODULE HOMEPAGES</h2>
<ul> <li>Project homepage on Google code (with SVN repository): <p>&lt;http://code.google.com/p/finance-bank-ie-permanenttsb&gt;</p> </li> <li>Project homepage on CPAN.org: <p>&lt;http://search.cpan.org/~pallotron/Finance-Bank-IE-PermanentTSB/&gt;</p> </li>
</ul> <h2>SYNOPSIS</h2>
<pre><code>    use Finance::Bank::IE::PermanentTSB;
    my %config = (
        "open24numba" =&gt; "your open24 number",
        "password" =&gt; "your internet password",
        "pan" =&gt; "your personal access number",
        "debug" =&gt; 1, # &lt;- enable debug messages
        );
    my $balance = Finance::Bank::IE::PermanentTSB-&gt;check_balance(\%config);
    if(not defined $balance) {
        print "Error!\n"
        exit;
    }
    foreach my $acc (@$balance) {
        printf ("%s ending with %s: %s\n",
            $acc-&gt;{'accname'},
            $acc-&gt;{'accno'},
            $acc-&gt;{'accbal'}
        );
    }
    my $statement = Finance::Bank::IE::PermanentTSB-&gt;account_statement(
        \%config, SWITCH_ACCOUNT, '2667','2008/12/01','2008/12/31');
    if(not defined $statement) {
        print "Error!\n"
        exit;
    }
    foreach my $row (@$statement) {
        printf("%s | %s | %s | %s |\n",
            $row-&gt;{date},
            $row-&gt;{description},
            $row-&gt;{euro_amount},
             $row-&gt;{balance}
        );
    }</code></pre><h2>SEE ALSO</h2>
<ul> <li><b>ptsb</b> - CLI tool to interact with your home banking &lt;http://search.cpan.org/~pallotron/Finance-Bank-IE-PermanentTSB/ptsb&gt;</li> <li>Ronan Waider's &quot;Finance::Bank::IE::BankOfIreland&quot; - &lt;http://search.cpan.org/~waider/Finance-Bank-IE/&gt;</li>
</ul> <h2>AUTHOR</h2>
<p>Angelo &quot;pallotron&quot; Failla, &lt;pallotron@freaknet.org&gt; - &lt;http://www.pallotron.net&gt; - &lt;http://www.vitadiunsysadmin.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2009 by Angelo &quot;pallotron&quot; Failla</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.8 or, at your option, any later version of Perl 5 you may have available.</p>
