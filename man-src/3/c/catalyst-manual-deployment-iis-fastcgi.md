---
title: "Catalyst::Manual::Deployment::IIS::FastCGI(3)"
name: "catalyst-manual-deployment-iis-fastcgi"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-manual-deployment-iis-fastcgi/"
description: "Catalyst::Manual::Deployment::IIS::FastCGI – Deploying Catalyst with Microsoft IIS"
---

<p>Catalyst::Manual::Deployment::IIS::FastCGI – Deploying Catalyst with Microsoft IIS</p> <h2>Microsoft IIS</h2>
<p>Probably the best way to deploy a Catalyst application on IIS is by using IIS as a front end proxy. However if you positively must use FastCGI (say due to internal IT policies) then this manual shows you how.</p>
<p>It is possible to run Catalyst under IIS with FastCGI, but only on IIS 6.0 (Microsoft Windows 2003), IIS 7.0 (Microsoft Windows 2008 and Vista), and (hopefully) its successors.</p>
<p>FastCGI is sometimes said to be supported on IIS 5.1 (Windows XP), but some features (specifically, wildcard mappings) are not supported. This prevents Catalyst applications from running on the server.</p>
<p>Let us assume that our server has the following layout:</p>

<pre>    d:\WWW\WebApp\                   path to our Catalyst application
    d:\strawberry\perl\bin\perl.exe  path to perl interpreter (with Catalyst installed)
    c:\windows                       Windows directory
</pre> <h3>Setup IIS 6.0 (Windows 2003)</h3>
<dl> 
<dt>Install FastCGI extension for IIS 6.0</dt> 
<dd>FastCGI is not a standard part of IIS 6 - you have to install it separately. For more info and the download, go to &lt;https://www.iis.net/downloads/microsoft/fastcgi-for-iis&gt;. Choose the appropriate version (32-bit/64-bit); installation is quite simple (in fact no questions, no options).</dd> 
<dt>Create a new website</dt> 
<dd>Open &quot;Control Panel&quot; &gt; &quot;Administrative Tools&quot; &gt; &quot;Internet Information Services Manager&quot;. Click &quot;Action&quot; &gt; &quot;New&quot; &gt; &quot;Web Site&quot;. After you finish the installation wizard you need to go to the new website's properties.</dd> 
<dt>Set website properties</dt> 
<dd>On the tab &quot;Web site&quot;, set proper values for: Site Description, IP Address, TCP Port, SSL Port, etc. <p>On the tab &quot;Home Directory&quot; set the following:</p>  <pre>    Local path: &quot;d:\WWW\WebApp\root&quot;
    Local path permission flags: check only &quot;Read&quot; + &quot;Log visits&quot;
    Execute permitions: &quot;Scripts only&quot;
    </pre> <p>Click &quot;Configuration&quot; button (still on Home Directory tab) then click &quot;Insert&quot; the wildcard application mapping, and in the next dialog set:</p>  <pre>    Executable: &quot;c:\windows\system32\inetsrv\fcgiext.dll&quot;
    Uncheck: &quot;Verify that file exists&quot;
    </pre> <p>Close all dialogs with &quot;OK&quot;.</p> </dd> 
<dt>Edit fcgiext.ini</dt> 
<dd>Put the following lines into c:\windows\system32\inetsrv\fcgiext.ini (on 64-bit system c:\windows\syswow64\inetsrv\fcgiext.ini):  <pre>    [Types]
    *:8=CatalystApp
    ;replace 8 with the identification number of the newly created website
    ;it is not so easy to get this number:
    ; - you can use utility &quot;c:\inetpub\adminscripts\adsutil.vbs&quot;
    ;   to list websites:   &quot;cscript adsutil.vbs ENUM /P /W3SVC&quot;
    ;   to get site name:   &quot;cscript adsutil.vbs GET /W3SVC/&lt;number&gt;/ServerComment&quot;
    ;   to get all details: &quot;cscript adsutil.vbs GET /W3SVC/&lt;number&gt;&quot;
    ; - or look where are the logs located:
    ;   c:\WINDOWS\SYSTEM32\Logfiles\W3SVC7\whatever.log
    ;   means that the corresponding number is &quot;7&quot;
    ;if you are running just one website using FastCGI you can use '*=CatalystApp'
    [CatalystApp]
    ExePath=d:\strawberry\perl\bin\perl.exe
    Arguments=&quot;d:\WWW\WebApp\script\webapp_fastcgi.pl -e&quot;
    ;by setting this you can instruct IIS to serve Catalyst static files
    ;directly not via FastCGI (in case of any problems try 1)
    IgnoreExistingFiles=0
    ;do not be fooled by Microsoft doc talking about &quot;IgnoreExistingDirectories&quot;
    ;that does not work and use &quot;IgnoreDirectories&quot; instead
    IgnoreDirectories=1
    </pre> </dd>
</dl> <h3>Setup IIS 7.0 (Windows 2008 and Vista)</h3>
<p>Microsoft IIS 7.0 has built-in support for FastCGI so you do not have to install any addons.</p>
<dl> 
<dt>Necessary steps during IIS7 installation</dt> 
<dd>During IIS7 installation, after you have added role &quot;Web Server (IIS)&quot; you need to check to install the role feature &quot;CGI&quot; (do not be nervous that it is not FastCGI). If you already have IIS7 installed you can add the &quot;CGI&quot; role feature through &quot;Control panel&quot; &gt; &quot;Programs and Features&quot;.</dd> 
<dt>Create a new website</dt> 
<dd>Open &quot;Control Panel&quot; &gt; &quot;Administrative Tools&quot; &gt; &quot;Internet Information Services Manager&quot; &gt; &quot;Add Web Site&quot;.  <pre>    site name: &quot;CatalystSite&quot;
    content directory: &quot;d:\WWW\WebApp\root&quot;
    binding: set proper IP address, port etc.
    </pre> </dd> 
<dt>Configure FastCGI</dt> 
<dd>You can configure FastCGI extension using commandline utility &quot;c:\windows\system32\inetsrv\appcmd.exe&quot;</dd>
</dl> <dl> 
<dt>Configuring section &quot;fastCgi&quot; (it is a global setting)</dt> 
<dd> <pre>  appcmd.exe set config -section:system.webServer/fastCgi /+&quot;[fullPath='d:\strawberry\perl\bin\perl.exe',arguments='d:\www\WebApp\script\webapp_fastcgi.pl -e',maxInstances='4',idleTimeout='300',activityTimeout='30',requestTimeout='90',instanceMaxRequests='1000',protocol='NamedPipe',flushNamedPipe='False']&quot; /commit:apphost
    </pre> </dd> 
<dt>Configuring proper handler (it is a site related setting)</dt> 
<dd> <pre>  appcmd.exe set config &quot;CatalystSite&quot; -section:system.webServer/handlers /+&quot;[name='CatalystFastCGI',path='*',verb='GET,HEAD,POST',modules='FastCgiModule',scriptProcessor='d:\strawberry\perl\bin\perl.exe|d:\www\WebApp\script\webapp_fastcgi.pl -e',resourceType='Unspecified',requireAccess='Script']&quot; /commit:apphost
    </pre> <p>Note: before launching the commands above, do not forget to change the site name and paths to values relevant for your server setup.</p> </dd>
</dl> 
<p><i>Setup of your application</i></p>
<p>Note that you <b>MUST</b> have the config setting &quot;use_request_uri_for_path&quot; set to true to work in IIS7 - if you do not have this then all sub paths in your application (e.g. /foo/bar) will resolve to the root path, i.e. /</p> <h2>AUTHORS</h2>
<p>Catalyst Contributors, see Catalyst.pm</p> <h2>COPYRIGHT</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as Perl itself.</p>
