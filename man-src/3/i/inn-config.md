---
title: "INN::Config(3)"
name: "inn-config"
section: "3"
letter: "i"
url: "/docs/linux/man/3-inn-config/"
description: "INN::Config – Export all the variables an INN Perl script might need"
---

<p>INN::Config – Export all the variables an INN Perl script might need</p> <h2>DESCRIPTION</h2>
<p>This Perl module sets up any and all the variables that an INN Perl script might need. More particularly, it allows using <i>inn.conf</i> variables: they are all provided by <b>innconfval</b>, as well as the version of INN (in the variable &quot;$INN::Config::VERSION&quot; for its short number form, on in &quot;$INN::Config::version&quot; for its complete form). Other useful variables are also provided (directories, files, programs, masks, parameters). The complete list can be obtained with the following script that prints them out:</p>

<pre>    use lib '&lt;pathnews&gt;/lib/perl';
    use INN::Config;
    use Data::Dumper;
    my ($varname, $value);
    foreach my $var (@INN::Config::EXPORT_OK) {
        if ($var =~ /^\$(.*)$/) {
            $varname = &quot;INN::Config::$1&quot;;
            $value = Dumper($$varname);
            $value =~ s/^\$VAR1 = //;
            print &quot;\$$varname = $value&quot;;
        } elsif ($var =~ /^\@(.*)$/) {
            $varname = &quot;INN::Config::$1&quot;;
            $value = Dumper(\@$varname);
            $value =~ s/^\$VAR1 = //;
            print &quot;\@$varname = $value&quot;;
        }
    }
</pre>
<p>A local Perl script named <i>innshellvars.pl.local</i> in <i>pathetc</i> will be loaded, if present and executable, at the end of the run of this module. A typical use is to add or override variables.</p>
<p>You only have to declare the module at the beginning of them:</p>

<pre>    use lib '&lt;pathnews&gt;/lib/perl';
    use INN::Config;
</pre>
<p>Then, you can for instance use:</p>

<pre>    print $INN::Config::localmaxartsize;
</pre>
<p>to print the value of <i>localmaxartsize</i> as it is set in <i>inn.conf</i>.</p>
<p>You can also specify a version when you import the module. If you write:</p>

<pre>    use INN::Config 2.5.0;
</pre>
<p>only versions of INN superior to 2.5.0 will be able to run the Perl script.</p>
<p>It is also possible to import the variables directly in your namespace if you specify what you want to import:</p>

<pre>    use INN::Config qw($localmaxartsize $pathbin);
</pre>
<p>Note that a legacy <i>innshellvars.pl</i> is also provided in <i>pathnews</i>/lib for compatibility reasons with old Perl scripts not shipped with INN. It was used by versions of INN anterior to 2.5.0. The corresponding scripts for Shell and Tcl are, however, still in use: <i>innshellvars</i> and <i>innshellvars.tcl</i>. They offer the same capabilities as this module.</p> <h2>HISTORY</h2>
<p><i>innshellvars.pl</i> was written by James Brister &lt;brister@vix.com&gt; for InterNetNews in 1996. It was converted to the INN::Config Perl module by Julien Élie in 2007.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-inn-conf/">inn.conf</a>(5), <a href="/docs/linux/man/1-innconfval/">innconfval</a>(1), <a href="/docs/linux/man/1-perl/">perl</a>(1).</p>
