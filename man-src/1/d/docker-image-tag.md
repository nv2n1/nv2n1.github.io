---

title: "docker-image-tag(1)"
name: "docker-image-tag"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-image-tag/"
description: "docker-image-tag – Create a tag TARGET_IMAGE that refers to SOURCE_IMAGE"
---

<p>docker-image-tag – Create a tag TARGET_IMAGE that refers to SOURCE_IMAGE</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker image tag SOURCE_IMAGE[:TAG] TARGET_IMAGE[:TAG]</code></pre><h2>DESCRIPTION</h2>
<p>Assigns a new alias to an image in a registry. An alias refers to the entire image name including the optional <b>TAG</b> after the ':'.</p>

 <h2>OPTIONS</h2>
<p><b>NAME</b> <br/> The image name which is made up of slash-separated name components, <br/> optionally prefixed by a registry hostname. The hostname must comply with <br/> standard DNS rules, but may not contain underscores. If a hostname is <br/> present, it may optionally be followed by a port number in the format <br/> <b>:8080</b>. If not present, the command uses Docker's public registry located at <br/> <b>registry-1.docker.io</b> by default. Name components may contain lowercase <br/> letters, digits and separators. A separator is defined as a period, one or <br/> two underscores, or one or more dashes. A name component may not start or end <br/> with a separator.</p>

<p><b>TAG</b> <br/> The tag assigned to the image to version and distinguish images with the same <br/> name. The tag name must be valid ASCII and may contain lowercase and <br/> uppercase letters, digits, underscores, periods and hyphens. A tag name <br/> may not start with a period or a hyphen and may contain a maximum of 128 <br/> characters.</p>

  <h2>Tagging an image referenced by ID</h2>
<p>To tag a local image with ID &quot;0e5574283393&quot; into the &quot;fedora&quot; repository with &quot;version1.0&quot;:</p>

<pre>docker image tag 0e5574283393 fedora/httpd:version1.0
</pre>
 <h2>Tagging an image referenced by Name</h2>
<p>To tag a local image with name &quot;httpd&quot; into the &quot;fedora&quot; repository with &quot;version1.0&quot;:</p>

<pre>docker image tag httpd fedora/httpd:version1.0
</pre>

<p>Note that since the tag name is not specified, the alias is created for an existing local version <b>httpd:latest</b>.</p>
 <h2>Tagging an image referenced by Name and Tag</h2>
<p>To tag a local image with name &quot;httpd&quot; and tag &quot;test&quot; into the &quot;fedora&quot; repository with &quot;version1.0.test&quot;:</p>

<pre>docker image tag httpd:test fedora/httpd:version1.0.test
</pre>
 <h2>Tagging an image for a private repository</h2>
<p>Before pushing an image to a private registry and not the central Docker registry you must tag it with the registry hostname and port (if needed).</p>

<pre>docker image tag 0e5574283393 myregistryhost:5000/fedora/httpd:version1.0
</pre>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker-image/">docker-image</a>(1)</b></p>
