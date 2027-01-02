---
title: "Carton::Doc::FAQ(3)"
name: "carton-doc-faq"
section: "3"
letter: "c"
url: "/docs/linux/man/3-carton-doc-faq/"
description: "Carton::Doc::FAQ – Frequently Asked Questions"
---

<p>Carton::Doc::FAQ – Frequently Asked Questions</p> <h2>QUESTIONS</h2> <h3>It looks useful, but what is the use case of this tool?</h3>
<p>The particular problem that carton is trying to address is this:</p>
<p>You develop a Perl-based application, possibly but not limited to webapps, with dozens of CPAN module dependencies. You install these modules on your development machine, and describe these dependencies in your <i>cpanfile</i>.</p>
<p>Now you get a production environment, either on PaaS provider or some VPS, you install the dependencies using &quot;cpanm --installdeps .&quot; and it will pull all the latest releases from CPAN as of today and everything just works.</p>
<p>A few weeks later, your application becomes more popular, and you think you need another machine to serve more requests. You set up another machine with vanilla perl installation and install the dependencies the same way. That will pull the <i>latest</i> releases from CPAN <i>on that date</i>, rather than the same as what you have today.</p>
<p>And that is the problem. It's not likely that everything just breaks one day, but there's always a chance that one of the dependencies breaks an API compatibility, or just uploaded a buggy version to CPAN on that particular day.</p>
<p>Carton allows you to <i>lock</i> these dependencies into a version controlled system, so that every time you deploy from a checkout, it is guaranteed that all the same versions are installed into the local environment.</p> <h3>How is this different from Pinto or CPAN::Mini::Inject?</h3>
<p>carton definitely shares the goal with these private CPAN repository management tool. But the main difference is that rather than creating an actual CPAN-like repository that works with any CPAN clients, Carton provides a way to install specific versions of distributions from CPAN, or any CPAN-like mirrors (as well as git repositories in the future version of Carton).</p>
<p>Existing tools are designed to work <i>with</i> CPAN clients such as CPAN or CPANPLUS, and have accomplished that by working around the CPAN mirror structure.</p>
<p>carton <i>internally</i> does the same thing, but its user interface is centered around the installer, by implementing a wrapper for cpanm, so you can use the same commands in the development mode and deployment mode.</p>
<p>Carton automatically maintains the cpanfile.snapshot file, which is meant to be version controlled, inside your application directory. You don't need a separate database, a directory or a web server to maintain tarballs outside your application. The <i>cpanfile.snapshot</i> file can always be generated with &quot;carton install&quot; command, and &quot;carton install&quot; on another machine can use the version in the snapshot.</p> <h3>I already use Pinto to create DarkPAN mirror. Can I use Carton with this?</h3>
<p>Yes, by specifying Pinto mirror as your Carton mirror, you can take a snapshot of your dependencies including your private modules on Pinto, or whatever DarkPAN mirror.</p> <h3>I'm already using perlbrew and local::lib. Can I use carton with this?</h3>
<p>If you're using local::lib already with perlbrew perl, possibly with the new &quot;perlbrew lib&quot; command, that's great! There are multiple benefits over using perlbrew and local::lib for development and use Carton for deployment.</p>
<p>The best practice and workflow to get your perl environment as clean as possible with lots of modules installed for quick development would be this:</p>
<ul> <li>Install fresh perl using perlbrew. The version must be the same against the version you'll run on the production environment.</li> <li>Once the installation is done, use &quot;perlbrew lib&quot; command to create a new local lib environment (let's call it <i>devel</i>) and always use the library as a default environment. Install as many modules as you would like into the <i>devel</i> library path. <p>This ensures to have a vanilla &quot;perl&quot; library path as clean as possible.</p> </li> <li>When you build a new project that you want to manage dependencies via Carton, turn off the <i>devel</i> local::lib and create a new one, like <i>myapp</i>. Install Carton and all of its dependencies to the <i>myapp</i> local::lib path. Then run &quot;carton install&quot; like you normally do. <p>Because <i>devel</i> and <i>myapp</i> are isolated, the modules you installed into <i>devel</i> doesn't affect the process when carton builds the dependency tree for your new project at all. This could often be critical when you have a conditional dependency in your tree, like Any::Moose.</p> </li>
</ul> <h3>I'm using perlbrew, but &quot;carton install&quot; uses system perl, how to fix?</h3>
<p>The issue is most likelly caused by a initial bad install of &quot;cpanm&quot; or &quot;carton&quot; or both, that ended up with a shebang line pointed to the (wrong) system perl.</p>
<dl> 
<dt>Re-install Carton on you perlbrew environment</dt> 
<dd>Run &quot;cpanm -f Carton&quot;. This will force-install Carton, and because your &quot;cpanm&quot; is now using the correct &quot;perl&quot;, the same will happen with &quot;carton&quot;.</dd>
</dl>
<p>Make sure the shebang (the first line) of your &quot;carton&quot; script points to the right perl path, rather than &quot;/usr/bin/perl&quot;.</p>
