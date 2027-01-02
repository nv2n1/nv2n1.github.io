---
title: "Config::Model::Cookbook::CreateModelFromDoc(3)"
name: "config-model-cookbook-createmodelfromdoc"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-cookbook-createmodelfromdoc/"
description: "Config::Model::Cookbook::CreateModelFromDoc – Create a configuration model from application documentation"
---

<p>Config::Model::Cookbook::CreateModelFromDoc – Create a configuration model from application documentation</p> <h2>VERSION</h2>
<p>version 2.166</p> <h2>Introduction</h2>
<p>This page shows step by step how was created &quot;Popcon&quot;'s model from &quot;Popcon&quot; documentation provided as comments in &quot;Popcon&quot;'s sample configuration file.</p> <h2>&quot;Popcon&quot; configuration file</h2>
<p>A quick looks in &quot;/etc&quot; directory shows that &quot;Popcon&quot;'s configuration is stored in &quot;/etc/popularity-contest.conf&lt;/t&quot;:</p>

<pre> # Config file for Debian's popularity-contest package.
 #
 # To change this file, use:
 #        dpkg-reconfigure popularity-contest
 #
 # You can also edit it by hand, if you so choose.
 #
 # See /usr/share/popularity-contest/default.conf for more info
 # on the options.
 MY_HOSTID=&quot;172921501FFFFFAAAA6897etc&quot;
 PARTICIPATE=&quot;yes&quot;
 USEHTTP=&quot;yes&quot;
 DAY=&quot;5&quot;
</pre>
<p>The important part is the mention of &quot;default.conf&quot; which contains all the required information to create &quot;Popcon&quot;'s configuration model.</p> <h2>&quot;Popcon&quot; documentation</h2>
<p>Let's start from &quot;default.conf&quot; file. Since this file is loaded by &quot;popcon&quot; <i>before</i> loading &quot;/etc/popularity-contest.conf&lt;/t&quot;, all values there can be used as application default values (aka <i>upstream_default</i>):</p>

<pre> # Default config file for Debian's popularity-contest package.
 #
 # Local overrides are in /etc/popularity-contest.conf
 # PARTICIPATE can be one of &quot;yes&quot; or &quot;no&quot;.
 # If you don't want to participate in the contest, say &quot;no&quot;
 # and we won't send messages.
 #
 # If this option is missing, the default is &quot;no&quot;.
 #
 PARTICIPATE=&quot;no&quot;
 # MAILTO specifies the address to e-mail statistics to each week.
 #
 MAILTO=&quot;survey@popcon.debian.org&quot;
 # MAILFROM is the forged sender email address you want to use in
 # email submitted to the popularity-contest.  If this is commented
 # out, no From: or Sender: lines will be added to the outgoing mail,
 # and it will be your MTA's job to add them.  This is usually what
 # you want.
 #
 # If your MTA is misconfigured or impossible to configure correctly,
 # and it always generates invalid From: and/or Sender: lines, you
 # can force different results by setting MAILFROM here.  This can
 # cause problems with spam bouncers, so most people should leave it
 # commented out.
 #
 #MAILFROM=&quot;root@example.org&quot;
 # SUBMITURLS is a space separated list of where to submit
 # popularity-contest reports using http.
 SUBMITURLS=&quot;http://popcon.debian.org/cgi-bin/popcon.cgi&quot;
 # USEHTTP enables http reporting.   Set this to 'yes' to enable it.
 USEHTTP=&quot;yes&quot;
 # HTTP_PROXY allows one to specify an HTTP proxy server, the syntax is
 # HTTP_PROXY=&quot;http://proxy:port&quot;. This overrides the environment
 # variable http_proxy.
 # MY_HOSTID is a secret number that the popularity-contest receiver
 # uses to keep track of your submissions.  Whenever you send in a
 # new entry, it overwrites the last one that had the same HOSTID.
 #
 # This key was generated automatically so you should normally just
 # leave it alone.
 #
 #MY_HOSTID=&quot;_ID_&quot;
</pre>
<p>This file contains everything we need:</p>
<ul> <li>Parameter names</li> <li>Documentation</li> <li>Default values</li>
</ul>
<p>Now, we will use our favorite editor to edit this file and add YAML tags that can be understood by &quot;cme meta edit&quot;</p> <h2>Creating the YAML skeleton</h2>
<p>&quot;cme meta edit&quot; is able to load a model described in YAML. To do this the above file needs to be translated in YAML. That's not as complicated as it may sound.</p>
<p>First, a YAML file must begin with <b>---</b>. Then the class must be declared:</p>

<pre> ---
 class:
   PopCon:
</pre>
<p>Note that, like with Python language, the indentation is important to define the structure of the file. Here, the &quot;PopCon&quot; class is followed by a ':' as it defines a new hierarchical level to describes the configuration elements of this class:</p>

<pre>     element:
</pre>
<p>Now we can deal with the configuration parameters. Let's detail the &quot;PARTICIPATE&quot; element. Here's the spec in from &quot;default.conf&quot;:</p>

<pre> # PARTICIPATE can be one of &quot;yes&quot; or &quot;no&quot;.
 # If you don't want to participate in the contest, say &quot;no&quot;
 # and we won't send messages.
 #
 # If this option is missing, the default is &quot;no&quot;.
 #
 PARTICIPATE=&quot;no&quot;
</pre>
<p>In the YAML file, the comments are copied in the &quot;description&quot; field and the value shown in &quot;default.conf&quot; is used as upstream default:</p>

<pre> ---
 class:
   PopCon:
     element:
       PARTICIPATE:
         upstream_default: no
         description: &gt;
          If you don't want to participate in the contest,
          say &quot;no&quot; and we won't send messages.
</pre>
<p>Likewise for the remaining parameters:</p>

<pre>       MAILTO:
         description: &gt;
          specifies the address to e-mail statistics to each week.
         default: 'survey@popcon.debian.org'
       MAILFROM:
         description: &gt;-
          MAILFROM is the forged sender email address you want to use
          in email submitted to the popularity-contest.  If this is
          commented out, no From: or Sender: lines will be added to the
          outgoing mail, and it will be your MTA's job to add them.  This
          is usually what you want.
          If your MTA is misconfigured or
          impossible to configure correctly, and it always generates
          invalid From: and/or Sender: lines, you can force different
          results by setting MAILFROM here.  This can cause problems with
          spam bouncers, so most people should leave it commented out.
</pre>
<p>In the description above, the &quot;chimping&quot; marker '-' after '&gt;' is used to keep paragraph formatting in the help.</p>

<pre>       SUBMITURLS:
         description: &gt;
          Space separated list of where to submit popularity-contest
          reports using http.
         default: &gt;
          http://popcon.debian.org/cgi-bin/popcon.cgi
       USEHTTP:
         description: &gt;
          enables http reporting.   Set this to 'yes' to enable it.
         default: &quot;yes&quot;
       HTTP_PROXY:
         description: &gt;
          allows one to specify an HTTP proxy server, the syntax is
          &quot;http://proxy:port&quot;. This overrides the environment variable
          http_proxy.
       MY_HOSTID:
         description: &gt;-
          secret number that the popularity-contest receiver uses to
          keep track of your submissions.  Whenever you send in a new
          entry, it overwrites the last one that had the same HOSTID.
          This key was generated automatically so you should normally
          just leave it alone.
</pre> <h2>Loading the YAML skeleton</h2>
<p>Now that the YAML file was created, you can turn it into a model and load it in the model editor GUI with the following command:</p>

<pre> cme meta edit popcon -load-yaml popcon.yml -force
</pre>
<p>Note that the model is incomplete: some mandatory parameters are missing from the YAML file so the <i>-force</i> option must be used. These missing parameters are also flagged with a red cross in the GUI.</p> <h2>Completing missing model parts</h2>
<p>To complete the model, the easiest way is to run the wizard to complete the missing values. In the GUI, you can use the menu &quot;File -&gt; wizard&quot; to launch the wizard. Then click on the 'OK' button in the new window.</p>
<p>The wizard will first stop on the parameter list (not because there's an error, but because the parameter list is flagged as <i>important</i>)</p>
<p>There, you can re-order the parameters by selecting one and clicking on one of the blue arrows to move it up or down. Once you're satisfied, click on <i>Next</i>.</p>
<p>The widget will now stop on the first missing information. Just select the correct type ('leaf' here), click 'store' and 'Next'.</p>
<p>You can repeat these steps until the wizard exits.</p> <h2>Specifying read and write backend</h2>
<p>Once the model is complete, it's time to specify how to read and write the file. In &quot;Popcon&quot; class specification:</p>
<ul> <li>right-click on <i>read_config</i></li> <li>click on <i>push new node</i> to create a new read specification</li> <li>right-click on the created item (shown at index &quot;<i>0</i>&quot;)</li>
</ul>
<p>You will get a window showing you the parameters to fill to specify the read backend.</p>
<p>Now fill the blank on the right side. The backend to use is &quot;ShellVar&quot; since <i>popularity-contest.conf</i> is made of shell variables.</p>
<p>Since the write specification is identical, there's no need to specify it. Config::Model will do the right thing.</p> <h2>Testing the model</h2>
<p>You can test the model by clicking on menu &quot;Test -&gt; Model&quot;. You will be shown the &quot;Popcon&quot; configuration editor GUI. The same that your users will get.</p>
<p>If everything is fine, you can quit the model editor (menu File-&gt;quit)</p> <h2>The resulting model</h2>
<p>The model you have just created is stored in &quot;lib/Config/Model/models/Popcon.pl&quot;.</p>
<p>You can test directly this model with :</p>

<pre>  cme edit -dev -try Popcon
</pre> <h2>Feedback welcome</h2>
<p>Feel free to send comments and suggestion about this page to the author.</p> <h2>AUTHORS</h2>
<p>Dominique Dumont &lt;ddumont at cpan.org&gt;</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2005-2022 by Dominique Dumont.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>
