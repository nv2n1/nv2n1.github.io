---
title: "Perlbal::Manual::Install(3)"
name: "perlbal-manual-install"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perlbal-manual-install/"
description: "Perlbal::Manual::Install – Steps, dependencies and requirements to install Perlbal"
---

<p>Perlbal::Manual::Install – Steps, dependencies and requirements to install Perlbal</p> <h3>VERSION</h3>
<p>Perlbal 1.78.</p> <h3>DESCRIPTION</h3>
<p>How to install Perlbal.</p> <h3>Installing Perlbal for the impatient</h3>
<pre>    $ perl -MCPAN -e shell
    cpan&gt; install Perlbal
</pre>
<p>App::cpanminus is also good at quickly installing Perlbal and all of its dependencies</p>

<pre>    $ cpanm Perlbal IO::AIO Perlbal::XS::HTTPHeaders
</pre>
<p>... will give you an ideal Perlbal environment.</p> <h3>Installing Perlbal (with a little more detail)</h3>
<p>You need to have perl on the machine. If you don't have it yet, you can grab it from http://www.perl.org/.</p>
<p>Having perl on the machine should give you access to the CPAN shell, one of several possible ways to install and upgrade Perl modules.</p>
<p>Start your CPAN shell:</p>

<pre>    $ perl -MCPAN -e shell
</pre>
<p>And now tell it to install Perlbal:</p>

<pre>    cpan&gt; install Perlbal
</pre>
<p>In the end you should see a message stating &quot;make install -- OK&quot; (if that's not the case, please refer to section Troubleshooting later in this document).</p> <h3>Installing Perlbal by hand (without using the CPAN shell)</h3>
<p>Head to &lt;http://search.cpan.org/dist/Perlbal/&gt; and find the download link. Download the file and untar it:</p>

<pre>    $ tar zxvf Perlbal-X.XX.tar.gz
</pre>
<p>Note that X.XX stands for the version number. Replace that with the latest version you got.</p>
<p>Now you need to create the Makefile and run it; we're also going to run the tests before installing Perlbal:</p>

<pre>    $ cd Perlbal-X.XX.tar.gz
    $ perl Makefile.PL
    $ make
    $ make test
    $ sudo make install
</pre> <h3>Installing the latest development version</h3>
<p>You can clone Perlbal's repository from github and install it by hand by following the next steps:</p>

<pre>    $ git clone http://github.com/perlbal/Perlbal.git
    $ cd Perlbal
    $ perl Makefile.PL
    $ make
    $ make test
    $ sudo make install
</pre> <h3>Optional Dependencies and Asynchronous IO</h3>
<p>It is very highly recommended that Perlbal::XS::HTTPHeaders is installed and enabled. If you have poor performance, the first thing to do is install Perlbal::XS::HTTPHeaders.</p>

<pre>    $ perl -MCPAN -e shell
    cpan&gt; install Perlbal::XS::HTTPHeaders
</pre>
<p>Enable it in your configuration:</p>

<pre>    XS enable headers
</pre>
<p>Perlbal checks for IO::AIO availability and uses it to perform asynchronous IO operations. If you're performing disk operations (e.g., using Perlbal as a web server), having IO::AIO will improve your response times.</p>
<p>The only thing required in order to benefit from this feature is to install IO::AIO:</p>

<pre>    $ perl -MCPAN -e shell
    cpan&gt; install IO::AIO
</pre>
<p>If you don't have IO::AIO installed a warning message will be displayed when you start perlbal:</p>

<pre>    WARNING:  AIO mode disabled or not available.
              Perlbal will run slowly under load if you're doing any
              disk operations. (e.g. web_server mode).
              Install IO::AIO for better performance.
</pre> <h3>Checking that Perlbal is successfully installed</h3>
<p>Perlbal is shipped with some sample configuration files that reside in the <i>conf</i> directory (of the source).</p>
<p>You can give Perlbal a try by heading to the directory where the source is and using the following command:</p>

<pre>    $ sudo perlbal -c conf/webserver.conf
</pre>
<p>By pointing your browser at &quot;localhost:80&quot; you should now see Perlbal responding (showing you the contents of &quot;/usr/share/doc&quot;).</p>
<p>Note that the <i>webserver.conf</i> file sets up a Perlbal web server that listens on port 80. If you already have something listening on port 80 you need to either stop that service or change the port number on <i>webserver.conf</i>.</p>
<p>Also note that if your machine doesn't have a &quot;/usr/share/docs&quot; directory you'll see an &quot;ERROR: Directory not found for service docs&quot; error message. Change the directory in the configuration file to something that exists.</p> <h3>Troubleshooting</h3>
<p><i>Prerequisites not found</i></p>
<p>If you're installing Perlbal by hand you may encounter some error messages describing how some prerequisites are not available:</p>

<pre>    user@machine:~/Perlbal-X.XX$ perl Makefile.PL
    Checking if your kit is complete...
    Looks good
    Warning: prerequisite BSD::Resource 0 not found.
    Warning: prerequisite Danga::Socket 1.44 not found.
    Warning: prerequisite HTTP::Date 0 not found.
    Warning: prerequisite HTTP::Response 0 not found.
    Warning: prerequisite Sys::Syscall 0 not found.
    Writing Makefile for Perlbal
</pre>
<p>This is perl's way of telling you that since you're installing Perlbal by hand you'll also need to install its prerequisites by hand. Your first choice is to download each of them separately and perform the same installation procedure for each. Unfortunately, they are all likely to have additional prerequisites. Recursively.</p>
<p>Alternately, see the following Troubleshooting item: &quot;No connection to the internet&quot;.</p>
<p><i>No connection to the internet</i></p>
<p>If you don't have a connection to the internet you can still install Perlbal, but you'll have to tranfer the source somehow to the machine.</p>
<p>Given that Perlbal has other module dependencies from CPAN (and those have their own dependencies too), here's a solution for this problem:</p>
<p>Step 1: On a machine with connection to the internet, install CPAN::Mini:</p>

<pre>    $ perl -MCPAN -e shell
    cpan&gt; install CPAN::Mini
</pre>
<p>Run &quot;minicpan&quot; to create a minimal CPAN mirror (it contains only the latest version of each module):</p>

<pre>    $ minicpan -l /home/user/minicpan/ -r http://cpan.org/
</pre>
<p>Now grab that directory and record it to something you can read on the other machine (e.g., a DVD, a hard drive).</p>
<p>Once you're on that machine, you can run the CPAN shell and tell it to look for distributions on the local directory where you now have your own CPAN mirror:</p>

<pre>    $ perl -MCPAN -e shell
    cpan&gt; o conf urllist push file:///home/user/path/to/minicpan
    cpan&gt; install Perlbal
</pre>
<p>If you want &quot;cpan&quot; to record this change don't forget to commit:</p>

<pre>    cpan&gt; o conf commit
</pre>
<p><i>No compiler available</i></p>
<p>If there's no compiler available on the machine you will probably see an error ending in something like:</p>

<pre>    Failed during this command:
     DORMANDO/Perlbal-X.XX.tar.gz : writemakefile NO '/usr/bin/perl Makefile.PL INSTALLDIRS=site' returned status -1
</pre>
<p>You need to install something like &quot;gcc&quot; (check &lt;http://gcc.gnu.org/&gt;).</p>
<p>After installing &quot;gcc&quot;, when trying to install Perlbal again you may get another error message:</p>

<pre>    cpan&gt; install Perlbal
    Running install for module 'Perlbal'
    Running make for D/DO/DORMANDO/Perlbal-X.XX.tar.gz
      Has already been unwrapped into directory /home/myself/.cpan/build/Perlbal-X.XX-GFko0J
      '/usr/bin/perl Makefile.PL INSTALLDIRS=site' returned status -1, won't make
    Running make test
      Make had some problems, won't test
    Running make install
      Make had some problems, won't install
</pre>
<p>This is the cpan shell assuming nothing changed in the system and skipping a few steps. You need to let it know you're willing to forget the past:</p>

<pre>    cpan&gt; look Perlbal
    $ rm -rf *
    $ exit
</pre>
<p>And now you can try installation again:</p>

<pre>    cpan&gt; install Perlbal
</pre> <h3>SEE ALSO</h3>
<p>Perlbal::Manual.</p>
