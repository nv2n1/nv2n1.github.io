---
title: "Catalyst::Manual::Tutorial::01_Intro(3)"
name: "catalyst-manual-tutorial-01_intro"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-manual-tutorial-01_intro/"
description: "Catalyst::Manual::Tutorial::01_Intro – Catalyst Tutorial - Chapter 1: Introduction"
---

<p>Catalyst::Manual::Tutorial::01_Intro – Catalyst Tutorial - Chapter 1: Introduction</p> <h2>OVERVIEW</h2>
<p>This is <b>Chapter 1 of 10</b> for the Catalyst tutorial.</p>
<p>Tutorial Overview</p>
<dl> 
<dt>1.</dt> 
<dd><b>01_Introduction</b></dd> 
<dt>2.</dt> 
<dd>Catalyst Basics</dd> 
<dt>3.</dt> 
<dd>More Catalyst Basics</dd> 
<dt>4.</dt> 
<dd>Basic CRUD</dd> 
<dt>5.</dt> 
<dd>Authentication</dd> 
<dt>6.</dt> 
<dd>Authorization</dd> 
<dt>7.</dt> 
<dd>Debugging</dd> 
<dt>8.</dt> 
<dd>Testing</dd> 
<dt>9.</dt> 
<dd>Advanced CRUD</dd> 
<dt>10.</dt> 
<dd>Appendices</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This tutorial provides a multi-part introduction to the Catalyst Web Framework. It seeks to provide a rapid overview of many of its most commonly used features. The focus is on the real-world best practices required in the construction of nearly all Catalyst applications.</p>
<p>Although the primary target of the tutorial is users new to the Catalyst framework, experienced users may wish to review specific sections (for example, how to use DBIC for their model classes, how to add authentication and authorization to an existing application, and/or form management).</p>
<p>The most recent code for the tutorial is included on the Tutorial Virtual Machine you can download from:</p>
<p>&lt;http://cattut.shadowcat.co.uk/&gt;</p>
<p>See &quot;STARTING WITH THE TUTORIAL VIRTUAL MACHINE&quot; below for instructions getting and using the VM.</p>
<p>Should you wish to download the code directly, you get pull it via the following command (note: will probably be switching to git soon):</p>

<pre>    svn co http://dev.catalyst.perl.org/repos/Catalyst/trunk/examples/Tutorial/ CatalystTutorial
</pre>
<p>This will download the most recent code for each chapter of the tutorial into the CatalystTutorial directory on your machine.</p>
<p>These reference implementations are provided so that when you follow the tutorial, you can use the code to ensure that your system is set up correctly (which shouldn't be an issue if you use the Tutorial Virtual Machine), :-) and that you have not inadvertently made any typographic errors, or accidentally skipped part of the tutorial.</p>
<p><b>NOTE: You can use any Perl-supported OS and environment to run</b> <b>Catalyst.</b> It should make little or no difference to Catalyst's operation, <b>but this tutorial has been written using the Debian-based</b> <b>Tutorial Virtual Machine</b> that you can download and use to work through the full tutorial step by step. <b>WE STRONGLY RECOMMEND THAT YOU USE</b> <b>THE VIRTUAL MACHINE IMAGE TO WORK THROUGH THE TUTORIAL</b> to avoid issues that may crop up if you are working with a different configuration. We have tested the Tutorial Virtual Machine to make sure all of the examples work correctly, but it is hard to guarantee this on other platforms and versions.</p>
<p>If you would prefer to install directly from CPAN and not use the Tutorial Virtual machine, you can download the example program and all the necessary dependencies to your local machine by installing the Task::Catalyst::Tutorial distribution:</p>

<pre>     cpan Task::Catalyst::Tutorial
</pre>
<p>This will also test to make sure the dependencies are working. If you have trouble installing these, please ask for help on the #catalyst IRC channel, or the Catalyst mailing list.</p>
<p>Subjects covered by the tutorial include:</p>
<ul> <li>A simple application that lists and adds books.</li> <li>The use of DBIx::Class (DBIC) for the model (including some of the more advanced techniques you will probably want to use in your applications).</li> <li>How to write CRUD (Create, Read, Update, and Delete) operations in Catalyst.</li> <li>Authentication (&quot;auth&quot;).</li> <li>Role-based authorization (&quot;authz&quot;).</li> <li>Attempts to provide an example showing current (5.9) Catalyst practices.</li> <li>The use of Template Toolkit (TT).</li> <li>Useful techniques for troubleshooting and debugging Catalyst applications.</li> <li>The use of SQLite as a database (with code also provided for MySQL and PostgreSQL). (Note: Because we make use of the DBIx::Class Object Relational Mapping [ORM] layer, out our application will be database agnostic and can easily be used by any of the databases supported by DBIx::Class.)</li> <li>The use of HTML::FormFu or HTML::FormHandler for automated form processing and validation.</li>
</ul>
<p>This tutorial makes the learning process its main priority. For example, the level of comments in the code found here would likely be considered excessive in a &quot;normal project.&quot; Because of their contextual value, this tutorial will generally favor inline comments over a separate discussion in the text. It also deliberately tries to demonstrate multiple approaches to various features (in general, you should try to be as consistent as possible with your own production code).</p>
<p>Furthermore, this tutorial tries to minimize the number of controllers, models, TT templates, and database tables. Although this does result in things being a bit contrived at times, the concepts should be applicable to more complex environments. More complete and complicated example applications can be found at &lt;http://wiki.catalystframework.org/wiki/resources/catalystexamples&gt; and in the &quot;examples&quot; area of the Catalyst Subversion repository at &lt;http://dev.catalyst.perl.org/repos/Catalyst/trunk/examples/&gt;.</p> <h2>STARTING WITH THE TUTORIAL VIRTUAL MACHINE</h2>
<p>The steps below briefly outline how you can download the Tutorial Virtual Machine. This document uses the term &quot;host machine&quot; to refer to the physical machine where you will run the virtualization software and boot up the VM. The terms &quot;guest machine&quot; or just &quot;VM&quot; refer to the virtual machine itself -- the thing where you actually do the tutorial (and that you boot up on the &quot;host machine&quot;).</p>
<p><b>Note:</b> Throughout the tutorial, we will shows the UNIX shell prompt as &quot;&quot;$&quot;&quot;. If you are using the Tutorial VM, the prompt will really be &quot;&quot;catalyst@catalyst:~$&quot;&quot; (where &quot;&quot;~&quot;&quot; will change to show your current directory), but we will keep it short and just use &quot;&quot;$&quot;&quot;.</p>
<dl> 
<dt>1.</dt> 
<dd>Download a Tutorial Virtual Machine image from &lt;http://cattut.shadowcat.co.uk/&gt; <p><b>A big thanks to Shadowcat Systems for hosting the virtual machines</b> <b>(and everything else they do for the Perl community)!</b></p> </dd> 
<dt>2.</dt> 
<dd>Uncompress the image on the &quot;host machine&quot;:  <pre>    MAINCOMPUTER:~$ tar zxvf CatalystTutorial.tgz
    </pre> </dd> 
<dt>3.</dt> 
<dd>Boot the virtual machine using a tool like VMWare Player &lt;https://www.vmware.com/products/workstation-player.html&gt; or VirtualBox &lt;https://www.virtualbox.org/&gt;.</dd> 
<dt>4.</dt> 
<dd>Once you get a login prompt, enter the username <b>catalyst</b> and a password for &quot;catalyst&quot;. You should now be at a prompt that looks like:  <pre>    catalyst login: catalyst
    Password: catalyst
    ...
    catalyst@catalyst:~$
    </pre> </dd> 
<dt>5.</dt> 
<dd>Type &quot;&quot;ifconfig&quot;&quot; to get the IP address assigned to the virtual machine. You should get output along the lines of:  <pre>    eth0  Link encap:Ethernet  HWaddr 00:01:22:3b:45:69
          inet addr:192.168.0.12  Bcast:192.168.0.255  Mask:255.255.255.0
    ...
    </pre> <p>You want the IP address on the second line below the &quot;eth0&quot; interface. The image is designed to automatically use a DHCP-assigned address.</p> <p>Try to ping this IP address from your &quot;host machine&quot; (main desktop):</p>  <pre>    MAINCOMPUTER:~$ ping 192.168.0.12
    PING 192.168.0.12 (192.168.0.12) 56(84) bytes of data.
    64 bytes from 192.168.0.12: icmp_req=1 ttl=255 time=4.97 ms
    64 bytes from 192.168.0.12: icmp_req=2 ttl=255 time=3.43 ms
    ...
    </pre> <p><b>Note:</b> The ping above is being originated <b>from</b> your <b>host machine</b> (main desktop) and going <b>to</b> your guest <b>virtual machine</b>, not the other way around.</p> <p>If you are not seeing a valid IP address or it's not responding to pings (for example, you get error messages along the lines of &quot;Request timed out&quot;, &quot;100% packet loss&quot;, or &quot;Destination Host Unreachable&quot;), there could be a few network-related issues you might need to sort out. See the section below &quot;Sorting Out Virtual Machine Network-Related Issues&quot; for additional information and troubleshooting advice.</p> <p><b>Note:</b> Remember this IP address... you will be using it throughout the tutorial.</p> </dd> 
<dt>6.</dt> 
<dd><b>From your main desktop machine</b>, open an SSH client and connect to the IP address found in the previous step. You should get a login prompt (accept the SSH key if you get a warning message about that). Login with the same username and password as we used in Step 4: <b>catalyst</b> / <b>catalyst</b>  <pre>    catalyst login: catalyst
    Password: catalyst
    ...
    catalyst@catalyst:~$
    </pre> </dd> 
<dt>7.</dt> 
<dd><b>Using the SSH session</b>, change to the sample code directory for Chapter 3 included with the Tutorial Virtual Machine and start the Catalyst Development Server:  <pre>    $ cd Final/Chapter03/MyApp
    $ perl script/myapp_server.pl
    </pre> </dd> 
<dt>8.</dt> 
<dd><b>From your main desktop machine</b> (the &quot;host machine&quot;), open a web browser and go to <b>http://A.B.C.D:3000/</b>, where &quot;A.B.C.D&quot; is the IP address to your virtual machine that you looked up in Step 5. For example, if your virtual machine is using the IP address 192.168.0.12, you would put the following URL into your web browser:  <pre>    http://192.168.0.12:3000/
    </pre> <p>Make sure you don't forget the <b>:3000</b> to use port 3000 instead of the usual port 80 that is used by HTTP by default.</p> <p>You should get a Catalyst Welcome Screen. If you do, feel free to jump right in to Chapter 2 of the tutorial. If you don't go get the Catalyst Welcome Screen, go back and carefully check each of the steps above.</p> </dd> 
<dt>9.</dt> 
<dd><b>Optional:</b> Also, to reduce download size, the Tutorial VM just includes a minimal command-line environment. You are free to use Debian's very capable &quot;apt&quot; package manager to install other packages. You will first want to pull the apt cache files with &quot;aptitude update&quot; (or &quot;apt-get update&quot; if you prefer apt-get). <p>The VI/VIM editor is already installed on the Tutorial Virtual Machine. In order to reduce the size of the download, Emacs is not pre-installed. Since people obviously have very strong opinions about which editor is best, :-) fortunately it's very easy to install Emacs:</p>  <pre>    $ sudo aptitude update
    $ sudo aptitude install emacs
    </pre> <p>In general, it is expected that people will boot up the Tutorial VM on their main desktop (the &quot;host machine&quot; using the terminology above) and then use that main desktop machine to SSH and web browse into the &quot;guest VM&quot; as they work through the tutorial. If you wish to install X Windows (or any other packages), just use the &quot;aptitude&quot; (or &quot;apt-get&quot;) Debian commands.</p> <p>For example, to install X Windows with Fluxbox (a lightweight WindowManager -- it is great for things like this tutorial since it's about 1/10th the size of other common X Windows environments), you can do:</p>  <pre>    $ sudo aptitude update
    $ sudo aptitude install xorg fluxbox iceweasel
    </pre> <p>And then start X Windows from the <b>VM Console</b> with this command:</p>  <pre>    $ startx
    </pre> <p>Note that if you want to start Fluxbox from an SSH session, you can use the &quot;sudo dpkg-reconfigure x11-common&quot; and select &quot;anybody&quot; from the menu. Otherwise, you will need to be on the actual &quot;VM console&quot; to start it.</p> <p>If you have a preference for the Gnome desktop environment, you can do:</p>  <pre>    $ sudo aptitude update
    $ sudo aptitude install gnome iceweasel
    $
    $ # You can reboot or start with 'startx', we will just reboot here
    $ reboot
    </pre> <p>For KDE, just substitute the package name &quot;&quot;kde&quot;&quot; for &quot;&quot;gnome&quot;&quot; above.</p>  <pre>    $ sudo aptitude install kde iceweasel
    </pre> <p>Note that &quot;iceweasel&quot; is basically used to install Firefox on Debian boxes. You can start it under X Windows with either the &quot;firefox&quot; command or the &quot;iceweasel&quot; command (or use the menus). You can get more information on Iceweasel at &lt;https://wiki.debian.org/Iceweasel&gt;.</p> <p>Also, you might need to add more memory to your virtual machine if you want to run X Windows (or other tools that might require additional memory). Consult the documentation of your virtualization software for instructions on how to do this (it's usually pretty simple).</p> </dd>
</dl>
<p>You may note that the Tutorial Virtual Machine uses local::lib so that the Perl modules are run from ~/perl5 (in this case, /home/catalyst/perl5) vs. the usual location of your &quot;system Perl&quot;. We recommend that you also consider using this very handy module. It can greatly ease the process of maintaining and testing different combinations or Perl modules across development, staging, and production servers. (The &quot;relocatable Perl&quot; feature can also be used to run both the modules <b>and</b> Perl itself from your home directory [or any other directory you chose]).</p>
<p><b>Note</b>: Please provide feedback on how the Virtual Machine approach for the tutorial works for you. If you have suggestions or comments, you can reach the author through the email address at the bottom of this page or via an RT ticket at &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Catalyst-Manual&gt;.</p> <h3>Sorting Out Virtual Machine Network-Related Issues</h3>
<p>In general, using a virtual machine to work through the tutorial is *much* easier than trying to do it in other environments, especially if you are new to Catalyst (or Perl or CPAN or ...). However, it's possible that you could run into a few network-related issues. The good news is that there is lots of information about the issue available via search engines on the Internet. Here is some background information to get you started.</p>
<p>In Step 5 of the prior section above, we assumed that a &quot;Bridged Mode&quot; configuration and DHCP will work (it should for most people). If DHCP is not working or is not available in your location, most virtual machine &quot;host&quot; environments let you select between one of several different types of networking between the &quot;guest&quot; and the &quot;host&quot; machine.</p>

<pre>    1) Bridged
    2) NAT
    3) Local host only
</pre>
<p>The Tutorial Virtual Machine defaults to &quot;Bridged&quot; -- this should result in the VM acting like another device on your network that will get a different DHCP IP address than the host machine. The advantage of this approach, is that you can easily SSH and web browse to the guest virtual machine. In general, this is the best option if you want to be able to boot up the VM and then use your SSH client and web browser from your main machine to connect into the virtual machine.</p>
<p>In some environments, you might have better luck with &quot;NAT&quot; (Network Address Translation) mode. With this configuration, the guest VM shares the same IP address as the host machine. The downside of this approach is that special configuration is required if you want to be able to SSH or web browse to the guest VM. The NAT option should automatically allow the VM &quot;outbound connection&quot; (e.g., to the Internet if you want to install additional Debian packages), but it requires special configuration if you want to get &quot;inbound connections&quot; that go from some other machine (including the &quot;host machine&quot;) into the VM. Some virtual machine host environments let you configure a &quot;static NAT&quot; or &quot;port forwarding&quot; to reach the guest OS, but others omit this functionality.</p>
<p>Note: NAT mode can work fine if you install X Windows and do the whole tutorial locally on the actual VM vs. using SSH and a web browser from your host machine.</p>
<p>&quot;Local host only&quot; mode let's the guest VM and the host machine talk on a &quot;private subnet&quot; that other devices in your network cannot reach. This can work as long as you don't need to go from the VM to the Internet (for example, to install other Debian packages).</p>
<p>Consult the documentation on your virtual machine host environment for help configuring the options above. Here are some links that might help:</p>
<ul> <li>&lt;https://web.archive.org/web/20160623183717/http://vmfaq.com/index.php?View=entry&amp;EntryID=34&gt;</li> <li>&lt;https://www.vmware.com/support/pubs/player_pubs.html&gt;</li> <li>&lt;https://www.virtualbox.org/manual/ch06.html&gt;</li>
</ul> <h2>VERSIONS AND CONVENTIONS USED IN THIS TUTORIAL</h2>
<p>This tutorial was built using the following resources. Please note that you may need to make adjustments for different environments and versions (note that trailing zeros in version numbers are not significant and may get dropped with some techniques for viewing them; for example, Catalyst v5.80020 might show up as 5.8002):</p>
<ul> <li>Debian 6 (Squeeze)</li> <li>Catalyst v5.90002</li> <li>Catalyst::Devel v1.34</li> <li>DBIx::Class v0.08195</li> <li>Catalyst::Model::DBIC::Schema v0.54</li> <li>Template Toolkit v2.22</li> <li>HTML::FormFu -- v0.09004</li> <li><b>NOTE:</b> You can check the versions you have installed with the following command (note the slash before the space):  <pre>    perl -M&lt;_mod_name_&gt;\ 999
    </pre> <p>or:</p>  <pre>    perl -M&lt;_mod_name_&gt; -e 'print &quot;$&lt;_mod_name_&gt;::VERSION\n&quot;'
    </pre> <p>For example:</p>  <pre>    perl -MCatalyst::Devel\ 999
    </pre> <p>or:</p>  <pre>    perl -MCatalyst::Devel -e 'print &quot;$Catalyst::Devel::VERSION\n&quot;;'
    </pre> </li> <li>This tutorial will show URLs in the format of &quot;http://localhost:3000&quot;, but if you are running your web browser from outside the Tutorial Virtual Machine, you will want to substitute the IP address of your VM for the &quot;localhost&quot; in the URLs (again, you can get the IP address for eth0 from the &quot;ifconfig&quot; command). For example, if your VM has an IP address of 192.168.0.12, you will want to use a base URL of &quot;http://192.168.0.12:3000&quot;. Note that the development server defaults to port 3000 (you can change with the &quot;-p&quot; option on the command line). <p><b>Please Note:</b> Depending on the web browser you are using, you might need to hit &quot;Shift+Reload&quot; or &quot;Ctrl+Reload&quot; to pull a fresh page when testing your application at various points (see &lt;https://en.wikipedia.org/wiki/Wikipedia:Bypass_your_cache&gt; for a comprehensive list of options for each browser).</p> <p>Also, the &quot;-k&quot; <b>keepalive option</b> to the development server can be necessary with some browsers (<b>especially Internet Explorer</b>).</p> </li>
</ul> <h2>DATABASES</h2>
<p>This tutorial will primarily focus on SQLite because of its simplicity of installation and use; however, modifications in the script required to support MySQL and PostgreSQL will be presented in the Appendix.</p>
<p><b>Note:</b> One of the advantages of using tools like Catalyst and DBIC is that applications become much more database independent. As such, you will notice that only the &quot;.sql&quot; files used to initialize the database change between database systems: most of the code generally remains the same.</p>
<p>You can jump to the next chapter of the tutorial here: Catalyst Basics</p> <h2>AUTHOR</h2>
<p>Kennedy Clark, &quot;hkclark@gmail.com&quot;</p>
<p>Feel free to contact the author for any errors or suggestions, but the best way to report issues is via the CPAN RT Bug system at &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Catalyst-Manual&gt;.</p>
<p>Copyright 2006-2011, Kennedy Clark, under the Creative Commons Attribution Share-Alike License Version 3.0 (&lt;https://creativecommons.org/licenses/by-sa/3.0/us/&gt;).</p>
