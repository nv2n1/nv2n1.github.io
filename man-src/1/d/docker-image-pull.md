---

title: "docker-image-pull(1)"
name: "docker-image-pull"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-image-pull/"
description: "docker-image-pull – Download an image from a registry"
---

<p>docker-image-pull – Download an image from a registry</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker image pull [OPTIONS] NAME[:TAG|@DIGEST]</code></pre><h2>DESCRIPTION</h2>
<p>This command pulls down an image or a repository from a registry. If there is more than one image for a repository (e.g., fedora) then all images for that repository name can be pulled down including any tags (see the option <b>-a</b> or <b>--all-tags</b>).</p>

<p>If you do not specify a <b>REGISTRY_HOST</b>, the command uses Docker's public registry located at <b>registry-1.docker.io</b> by default.</p>

 <h2>EXAMPLES</h2> <h3>Pull an image from Docker Hub</h3>
<p>To download a particular image, or set of images (i.e., a repository), use <b>docker image pull</b> (or the <b>docker pull</b> shorthand). If no tag is provided, Docker Engine uses the <b>:latest</b> tag as a default. This example pulls the <b>debian:latest</b> image:</p>

<pre>$ docker image pull debian
Using default tag: latest
latest: Pulling from library/debian
e756f3fdd6a3: Pull complete
Digest: sha256:3f1d6c17773a45c97bd8f158d665c9709d7b29ed7917ac934086ad96f92e4510
Status: Downloaded newer image for debian:latest
docker.io/library/debian:latest
</pre>

<p>Docker images can consist of multiple layers. In the example above, the image consists of a single layer; <b>e756f3fdd6a3</b>.</p>

<p>Layers can be reused by images. For example, the <b>debian:bookworm</b> image shares its layer with the <b>debian:latest</b>. Pulling the <b>debian:bookworm</b> image therefore only pulls its metadata, but not its layers, because the layer is already present locally:</p>

<pre>$ docker image pull debian:bookworm
bookworm: Pulling from library/debian
Digest: sha256:3f1d6c17773a45c97bd8f158d665c9709d7b29ed7917ac934086ad96f92e4510
Status: Downloaded newer image for debian:bookworm
docker.io/library/debian:bookworm
</pre>

<p>To see which images are present locally, use the <b><a href="/docs/linux/man/1-docker-images/">docker-images</a>(1)</b> command:</p>

<pre>$ docker images
REPOSITORY   TAG        IMAGE ID       CREATED        SIZE
debian       bookworm   4eacea30377a   8 days ago     124MB
debian       latest     4eacea30377a   8 days ago     124MB
</pre>

<p>Docker uses a content-addressable image store, and the image ID is a SHA256 digest covering the image's configuration and layers. In the example above, <b>debian:bookworm</b> and <b>debian:latest</b> have the same image ID because they are the <i>same</i> image tagged with different names. Because they are the same image, their layers are stored only once and do not consume extra disk space.</p>

<p>For more information about images, layers, and the content-addressable store, refer to understand images, containers, and storage drivers ⟨https://docs.docker.com/storage/storagedriver/⟩ in the online documentation.</p>
 <h2>Pull an image by digest (immutable identifier)</h2>
<p>So far, you've pulled images by their name (and &quot;tag&quot;). Using names and tags is a convenient way to work with images. When using tags, you can <b>docker image pull</b> an image again to make sure you have the most up-to-date version of that image. For example, <b>docker image pull ubuntu:24.04</b> pulls the latest version of the Ubuntu 24.04 image.</p>

<p>In some cases you don't want images to be updated to newer versions, but prefer to use a fixed version of an image. Docker enables you to pull an image by its <i>digest</i>. When pulling an image by digest, you specify <i>exactly</i> which version of an image to pull. Doing so, allows you to &quot;pin&quot; an image to that version, and guarantee that the image you're using is always the same.</p>

<p>To know the digest of an image, pull the image first. Let's pull the latest <b>ubuntu:24.04</b> image from Docker Hub:</p>

<pre>$ docker image pull ubuntu:24.04
24.04: Pulling from library/ubuntu
125a6e411906: Pull complete
Digest: sha256:2e863c44b718727c860746568e1d54afd13b2fa71b160f5cd9058fc436217b30
Status: Downloaded newer image for ubuntu:24.04
docker.io/library/ubuntu:24.04
</pre>

<p>Docker prints the digest of the image after the pull has finished. In the example above, the digest of the image is:</p>

<pre>sha256:2e863c44b718727c860746568e1d54afd13b2fa71b160f5cd9058fc436217b30
</pre>

<p>Docker also prints the digest of an image when <i>pushing</i> to a registry. This may be useful if you want to pin to a version of the image you just pushed.</p>

<p>A digest takes the place of the tag when pulling an image, for example, to pull the above image by digest, run the following command:</p>

<pre>$ docker image pull ubuntu@sha256:2e863c44b718727c860746568e1d54afd13b2fa71b160f5cd9058fc436217b30
docker.io/library/ubuntu@sha256:2e863c44b718727c860746568e1d54afd13b2fa71b160f5cd9058fc436217b30: Pulling from library/ubuntu
Digest: sha256:2e863c44b718727c860746568e1d54afd13b2fa71b160f5cd9058fc436217b30
Status: Image is up to date for ubuntu@sha256:2e863c44b718727c860746568e1d54afd13b2fa71b160f5cd9058fc436217b30
docker.io/library/ubuntu@sha256:2e863c44b718727c860746568e1d54afd13b2fa71b160f5cd9058fc436217b30
</pre>

<p>Digest can also be used in the <b>FROM</b> of a Dockerfile, for example:</p>

<pre>FROM ubuntu@sha256:2e863c44b718727c860746568e1d54afd13b2fa71b160f5cd9058fc436217b30
LABEL org.opencontainers.image.authors=&quot;some maintainer &lt;maintainer@example.com&gt;&quot;
</pre>

 
<p><b>Note</b></p>

<p>Using this feature &quot;pins&quot; an image to a specific version in time. Docker does therefore not pull updated versions of an image, which may include security updates. If you want to pull an updated image, you need to change the digest accordingly.</p>
  <h2>Pull from a different registry</h2>
<p>By default, <b>docker image pull</b> pulls images from Docker Hub. It is also possible to manually specify the path of a registry to pull from. For example, if you have set up a local registry, you can specify its path to pull from it. A registry path is similar to a URL, but does not contain a protocol specifier (<b>https://</b>).</p>

<p>The following command pulls the <b>testing/test-image</b> image from a local registry listening on port 5000 (<b>myregistry.local:5000</b>):</p>

<pre>$ docker image pull myregistry.local:5000/testing/test-image
</pre>

<p>Registry credentials are managed by <b><a href="/docs/linux/man/1-docker-login/">docker-login</a>(1)</b>.</p>

<p>Docker uses the <b>https://</b> protocol to communicate with a registry, unless the registry is allowed to be accessed over an insecure connection. Refer to the insecure registries ⟨https://docs.docker.com/engine/reference/commandline/dockerd/#insecure-registries⟩ section in the online documentation for more information.</p>
 <h2>Pull a repository with multiple images</h2>
<p>By default, <b>docker image pull</b> pulls a <i>single</i> image from the registry. A repository can contain multiple images. To pull all images from a repository, provide the <b>-a</b> (or <b>--all-tags</b>) option when using <b>docker image pull</b>.</p>

<p>This command pulls all images from the <b>ubuntu</b> repository:</p>

<pre>$ docker image pull --all-tags ubuntu
Pulling repository ubuntu
ad57ef8d78d7: Download complete
105182bb5e8b: Download complete
511136ea3c5a: Download complete
73bd853d2ea5: Download complete
....
Status: Downloaded newer image for ubuntu
</pre>

<p>After the pull has completed use the <b>docker image ls</b> (or <b>docker images</b> shorthand) command to see the images that were pulled. The example below shows all the <b>ubuntu</b> images that are present locally:</p>

<pre>$ docker image ls --filter reference=ubuntu
REPOSITORY   TAG       IMAGE ID       CREATED        SIZE
ubuntu       22.04     8a3cdc4d1ad3   3 weeks ago    77.9MB
ubuntu       jammy     8a3cdc4d1ad3   3 weeks ago    77.9MB
ubuntu       24.04     35a88802559d   6 weeks ago    78.1MB
ubuntu       latest    35a88802559d   6 weeks ago    78.1MB
ubuntu       noble     35a88802559d   6 weeks ago    78.1MB
</pre>
 <h2>Cancel a pull</h2>
<p>Killing the <b>docker image pull</b> process, for example by pressing <b>CTRL-c</b> while it is running in a terminal, will terminate the pull operation.</p>

<pre>$ docker image pull ubuntu
Using default tag: latest
latest: Pulling from library/ubuntu
a3ed95caeb02: Pulling fs layer
236608c7b546: Pulling fs layer
^C
</pre>

<p>The Engine terminates a pull operation when the connection between the Docker Engine daemon and the Docker Engine client initiating the pull is lost. If the connection with the Engine daemon is lost for other reasons than a manual interaction, the pull is also aborted.</p>

 <h2>OPTIONS</h2>
<p><b>-a</b>, <b>--all-tags</b>[=false] 	Download all tagged images in the repository</p>

<p><b>--platform</b>=&quot;&quot; 	Set platform if server is multi-platform capable</p>

<p><b>-q</b>, <b>--quiet</b>[=false] 	Suppress verbose output</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker-image/">docker-image</a>(1)</b></p>
