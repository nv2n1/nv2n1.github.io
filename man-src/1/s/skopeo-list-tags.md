---
title: "skopeo-list-tags(1)"
name: "skopeo-list-tags"
section: "1"
letter: "s"
url: "/docs/linux/man/1-skopeo-list-tags/"
description: "skopeo-list-tags – List image names in a transport-specific collection of images."
---

<p>skopeo-list-tags – List image names in a transport-specific collection of images.</p>
 <h2>SYNOPSIS</h2>
<p>skopeo list-tags [options] source-image</p><p>Return a list of tags from source-image in a registry or a local docker-archive file.</p><p>source-image name of the repository to retrieve a tag listing from or a local docker-archive file.</p><h2>OPTIONS</h2>
<p>See also <a href="/docs/linux/man/1-skopeo/">skopeo</a>(1) for options placed before the subcommand name.</p>

<p><b>--authfile</b> <i>path</i></p>

<p>Path of the updated registry credentials file. On Linux, the default is ${XDG_RUNTIME_DIR}/containers/auth.json. See <b><a href="/docs/linux/man/5-containers-auth-json/">containers-auth.json</a></b>(5) for more details about the credential search mechanism and defaults on other platforms.</p>

<p>Use <b>skopeo login</b> to manage the credentials.</p>

<p>The default value of this option is read from the <b>REGISTRY\_AUTH\_FILE</b> environment variable.</p>

<p><b>--creds</b> <i>username[:password]</i> for accessing the registry.</p>

<p><b>--cert-dir</b> <i>path</i></p>

<p>Use certificates at <i>path</i> (*.crt, *.cert, *.key) to connect to the registry.</p>

<p><b>--help</b>, <b>-h</b></p>

<p>Print usage statement</p>

<p><b>--no-creds</b></p>

<p>Access the registry anonymously.</p>

<p><b>--registry-token</b> <i>Bearer token</i></p>

<p>Bearer token for accessing the registry.</p>

<p><b>--retry-times</b></p>

<p>The number of times to retry. By default, no retries are attempted.</p>

<p><b>--retry-delay</b></p>

<p>Fixed delay between retries. If not set (or set to 0s), retry wait time will be exponentially increased based on the number of failed attempts.</p>

<p><b>--tls-verify</b>=<i>bool</i></p>

<p>Require HTTPS and verify certificates when talking to the container registry or daemon. Default to registry.conf setting.</p>

<p><b>--username</b></p>

<p>The username to access the registry.</p>

<p><b>--password</b></p>

<p>The password to access the registry.</p>
 <h2>REPOSITORY NAMES</h2>
<p>Repository names are transport-specific references as each transport may have its own concept of a &quot;repository&quot; and &quot;tags&quot;.</p>

<p>This commands refers to repositories using a <i>transport</i><b>:</b><i>details</i> format. The following formats are supported:</p>

<p><b>docker://</b><i>docker-repository-reference</i> <br/> A repository in a registry implementing the &quot;Docker Registry HTTP API V2&quot;. <br/> A <i>docker-repository-reference</i> is of the form: <b>registryhost:port/repositoryname</b> which is similar to an <i>image-reference</i> but with no tag or digest allowed as the last component (e.g no <b>:latest</b> or <b>@sha256:xyz</b>)</p>

<pre>  Examples of valid docker-repository-references:
    &quot;docker.io/myuser/myrepo&quot;
    &quot;docker.io/nginx&quot;
    &quot;docker.io/library/fedora&quot;
    &quot;localhost:5000/myrepository&quot;
  Examples of invalid references:
    &quot;docker.io/nginx:latest&quot;
    &quot;docker.io/myuser/myimage:v1.0&quot;
    &quot;docker.io/myuser/myimage@sha256:f48c4cc192f4c3c6a069cb5cca6d0a9e34d6076ba7c214fd0cc3ca60e0af76bb&quot;
</pre>

<p>**docker-archive:path[:docker-reference] <br/> more than one images were stored in a docker save-formatted file.</p>
 <h2>EXAMPLES</h2> <h3>Docker Transport</h3>
<p>To get the list of tags in the &quot;fedora&quot; repository from the docker.io registry (the repository name expands to &quot;library/fedora&quot; per docker transport canonical form):</p>

<pre>$ skopeo list-tags docker://docker.io/fedora
{
    &quot;Repository&quot;: &quot;docker.io/library/fedora&quot;,
    &quot;Tags&quot;: [
        &quot;20&quot;,
        &quot;21&quot;,
        &quot;22&quot;,
        &quot;23&quot;,
        &quot;24&quot;,
        &quot;25&quot;,
        &quot;26-modular&quot;,
        &quot;26&quot;,
        &quot;27&quot;,
        &quot;28&quot;,
        &quot;29&quot;,
        &quot;30&quot;,
        &quot;31&quot;,
        &quot;32&quot;,
        &quot;branched&quot;,
        &quot;heisenbug&quot;,
        &quot;latest&quot;,
        &quot;modular&quot;,
        &quot;rawhide&quot;
    ]
}
</pre>

<p>To list the tags in a local host docker/distribution registry on port 5000, in this case for the &quot;fedora&quot; repository:</p>

<pre>$ skopeo list-tags docker://localhost:5000/fedora
{
    &quot;Repository&quot;: &quot;localhost:5000/fedora&quot;,
    &quot;Tags&quot;: [
        &quot;latest&quot;,
        &quot;30&quot;,
        &quot;31&quot;
    ]
}
</pre>
 <h3>Docker-archive Transport</h3>
<p>To list the tags in a local docker-archive file:</p>

<pre>$ skopeo list-tags docker-archive:/tmp/busybox.tar.gz
{
    &quot;Tags&quot;: [
        &quot;busybox:1.28.3&quot;
    ]
}
</pre>

<p>Also supports more than one tags in an archive:</p>

<pre>$ skopeo list-tags docker-archive:/tmp/docker-two-images.tar.gz
{
    &quot;Tags&quot;: [
        &quot;example.com/empty:latest&quot;,
        &quot;example.com/empty/but:different&quot;
    ]
}
</pre>

<p>Will include a source-index entry for each untagged image:</p>

<pre>$ skopeo list-tags docker-archive:/tmp/four-tags-with-an-untag.tar
{
    &quot;Tags&quot;: [
        &quot;image1:tag1&quot;,
        &quot;image2:tag2&quot;,
        &quot;@2&quot;,
        &quot;image4:tag4&quot;
    ]
}
</pre>

 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-skopeo/">skopeo</a>(1), skopeo-login(1), <a href="/docs/linux/man/1-docker-login/">docker-login</a>(1), <a href="/docs/linux/man/5-containers-auth-json/">containers-auth.json</a>(5), containers-transports(1)</p>
 <h2>AUTHORS</h2>
<p>Zach Hill zach@anchore.com ⟨mailto:zach@anchore.com⟩</p>
