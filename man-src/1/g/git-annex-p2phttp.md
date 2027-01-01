---
title: "git-annex-p2phttp(1)"
name: "git-annex-p2phttp"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-p2phttp/"
description: "git-annex-p2phttp – HTTP server for the git-annex API"
---

<p>git-annex-p2phttp – HTTP server for the git-annex API</p> <h2>SYNOPSIS</h2>
<pre><code>git-annex p2phttp</code></pre><h2>DESCRIPTION</h2>
<p>This is a HTTP server for the git-annex API. It is the git-annex equivilant of <a href="/docs/linux/man/1-git-http-backend/">git-http-backend</a>(1), for serving a repository over HTTP with write access for authenticated users.</p>
<p>This does not serve a git repository over HTTP, only the git-annex API.</p>
<p>By default, this serves the git-annex API for the git-annex repository in the current working directory. It can also serve more than one repository, see the <b>--directory</b> parameter.</p>
<p>Typically a remote will have <b>remote.name.url</b> set to a http url as usual, and <b>remote.name.annexUrl</b> set to an annex+http url such as &quot;annex+http://example.com/git-annex/&quot;. The annex+http url is served by this server, and uses port 9417 by default.</p>
<p>Note that, when <b>remote.name.url</b> and <b>remote.name.annexUrl</b> contain the same hostname, they are assumed by git-annex to support the same users and passwords. So, git-annex will use the password for the <b>remote.name.url</b> to log into the <b>remote.name.annexUrl</b>.</p>
<p>As well as serving the git-annex HTTP API, this server provides a convenient way to download the content of any key, by using the path &quot;/git-annex/$uuid/$key&quot;. For example:</p>
<p> <br/> $ curl http://example.com:9417/git-annex/f11773f0-11e1-45b2-9805-06db16768efe/key/SHA256E-s6--5891b5b522d5df086d0ff0b110fbd9d21bb4fc7163af34d08286a2e846f6be03 <br/> hello</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--directory=path</b></dt> 
 
 
<dd>Serve each git-annex repository found in subdirectories of the directory. For example, <b>--directory=/foo</b> will find git-annex repositories in <b>/foo/bar</b>, <b>/foo/user/bar</b>, and so on. Note that a git-annex repository located within another git-annex repository will not be found.</dd> 
 
<dd>This option can be provided more than once to serve several directories full of git-annex repositories.</dd> 
 
<dd>New git-annex repositories can be added to the directory, and will be noticed and served immediately. There is no need to restart the server.</dd> 
 
<dd>When a git-annex repository is removed from the directory, the server will stop serving it as well. This may not be immediate, as some files in the deleted repository may still be open.</dd> 
<dt><b>--jobs=N</b> <b>-JN</b></dt> 
<dd>This or annex.jobs must be set to configure the number of worker threads, per repository served, that serve connections to the webserver.</dd> 
 
<dd>Since the webserver itself also uses one of these threads, this needs to be set to 2 or more.</dd> 
 
<dd>A good choice is often one worker per CPU core: <b>--jobs=cpus</b></dd> 
<dt><b>--proxyconnections=N</b></dt> 
<dd>When serving a repository that is configured to act as a proxy for some of its remotes, this is the maximum number of idle connections to keep open to proxied remotes.</dd> 
 
<dd>The default is 1.</dd> 
<dt><b>--clusterjobs=N</b></dt> 
<dd>When serving a repository that is a gateway for a cluster, this is the number of concurrent jobs to use to access nodes of the cluster, per connection to the webserver.</dd> 
 
<dd>The default is 1.</dd> 
 
<dd>A good choice for this will be a balance between the number of nodes in the cluster and the value of <b>--jobs</b>.</dd> 
 
<dd>For example, if the cluster has 4 nodes, and <b>--jobs=4</b>, using <b>--clusterjobs=4</b> will make all nodes in the cluster be accessed concurrently, which is often optimal. But around 20 cores can be needed when the webserver is busy.</dd> 
<dt><b>--port=N</b></dt> 
<dd>Port to listen on. The default is port 9417, which is the default port used for an annex+http or annex+https url.</dd> 
 
<dd>It is not recommended to run this command as root in order to use a low port like port 80. It will not drop permissions when run as root.</dd> 
<dt><b>--bind=address</b></dt> 
<dd>What address to bind to. The default is to bind to all addresses.</dd> 
<dt><b>--socket=path</b></dt> 
<dd>Rather than binding to an address, create and listen to a unix domain socket at the specified location. This can be useful when proxying to <b>git-annex p2phttp</b>.</dd> 
<dt><b>--certfile=filename</b> </dt> 
<dd>TLS certificate file to use. Combining this with <b>--privatekeyfile</b> makes the server use HTTPS.</dd> 
<dt><b>--privatekeyfile=filename</b></dt> 
<dd>TLS private key file to use. Combining this with <b>--certfile</b> makes the server use HTTPS.</dd> 
<dt><b>--chainfile=filename</b></dt> 
<dd>TLS chain file to use. This option can be repeated any number of times.</dd> 
<dt><b>--authenv</b></dt> 
<dd>Allows users to be authenticated with a username and password. For security, this only allows authentication when the user connects over HTTPS.</dd> 
 
<dd>To configure the passwords, set environment variables like <b>GIT_ANNEX_P2PHTTP_PASSWORD_alice=foo123</b></dd> 
 
<dd>The permissions of users can also be configured by setting environment variables like <b>GIT_ANNEX_P2PHTTP_PERMISSIONS_alice=readonly</b>. The value can be either &quot;readonly&quot; or &quot;appendonly&quot;. When this is not set, the default is to give the user full read+write+remove access.</dd> 
<dt><b>--authenv-http</b></dt> 
<dd>Like <b>--authenv</b>, but allows authentication when the user connects over HTTP. This is not secure, since HTTP basic authentication is not encrypted.</dd> 
<dt><b>--unauth-readonly</b></dt> 
<dd>Allows unauthenticated users to read the repository, but not make modifications to it.</dd> 
 
<dd>This can be combined with <b>--authenv</b> or <b>--authenv-http</b> to allow anonymous readonly access, and authenticated write access.</dd> 
<dt><b>--unauth-appendonly</b></dt> 
<dd>Allows unauthenticated users to read the repository, and store data in it, but not remove data from it.</dd> 
 
<dd>This can be combined with <b>--authenv</b> or <b>--authenv-http</b> to allow anonymous appendonly access, and authenticated remove access.</dd> 
<dt><b>--unauth-nolocking</b></dt> 
<dd>By default, when <b>--unauth-readonly</b> or <b>--unauth-appendonly</b> is used, unauthenticated users are allowed to lock content in the repository. This option prevents that.</dd> 
 
<dd>Locking content prevents it from being dropped from the repository so it may be that an unauthenticated user abuses that, and this option can be used in such a situation.</dd> 
 
<dd>Note that enabling this option will prevent unauthenticated users from dropping content from their other remotes in some cases.</dd> 
<dt><b>--wideopen</b></dt> 
<dd>Gives unauthenticated users full read+write+remove access to the repository.</dd> 
 
<dd>Please think carefully before enabling this option.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p><a href="/docs/linux/man/1-git-http-backend/">git-http-backend</a>(1)</p>
<p><a href="/docs/linux/man/1-git-annex-shell/">git-annex-shell</a>(1)</p>
<p>git-annex-updateproxy(1)</p>
<p>git-annex-initcluster(1)</p>
<p>git-annex-updatecluster(1)</p>
<p>&lt;https://git-annex.branchable.com/design/p2p_protocol_over_http/&gt;</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
<p>&lt;http://git-annex.branchable.com/&gt;</p>
