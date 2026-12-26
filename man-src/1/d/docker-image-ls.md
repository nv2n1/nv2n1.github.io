---

title: "docker-image-ls(1)"
name: "docker-image-ls"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-image-ls/"
description: "docker-image-ls – List images"
---

<p>docker-image-ls – List images</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker image ls [OPTIONS] [REPOSITORY[:TAG]]</code></pre><h2>DESCRIPTION</h2>
<p>This command lists the images stored in the local Docker repository.</p>

<p>By default, intermediate images, used during builds, are not listed. Some of the output, e.g., image ID, is truncated, for space reasons. However the truncated image ID, and often the first few characters, are enough to be used in other Docker commands that use the image ID. The output includes repository, tag, image ID, date created and the virtual size.</p>

<p>The title REPOSITORY for the first title may seem confusing. It is essentially the image name. However, because you can tag a specific image, and multiple tags (image instances) can be associated with a single name, the name is really a repository for all tagged images of the same name. For example consider an image called ubuntu. It may be tagged with 24.04 or 22.04, etc. to manage different versions.</p>
 <h2>Filters</h2>
<p>Filters the output based on these conditions:</p>
<ul> <li>dangling=(true|false) - find unused images</li> <li>label= or label==</li> <li>before=([:tag]||image@digest ⟨mailto:image@digest⟩)</li> <li>since=([:tag]||image@digest ⟨mailto:image@digest⟩)</li> <li>reference=(pattern of an image reference)  </li>
</ul> <h2>Format</h2>
<p>Format the output using the given Go template. <br/> Valid placeholders: <br/> .ID - Image ID <br/> .Repository - Image repository <br/> .Tag - Image tag <br/> .Digest - Image digest <br/> .CreatedSince - Elapsed time since the image was created <br/> .CreatedAt - Time when the image was created <br/> .Size - Image disk size</p>

  <h2>Listing the images</h2>
<p>To list the images in a local repository (not the registry) run:</p>

<pre>docker image ls
</pre>

<p>The list will contain the image repository name, a tag for the image, and an image ID, when it was created and its virtual size. Columns: REPOSITORY, TAG, IMAGE ID, CREATED, and SIZE.</p>

<p>The <b>docker image ls</b> command takes an optional <b>[REPOSITORY[:TAG]]</b> argument that restricts the list to images that match the argument. If you specify <b>REPOSITORY</b> but no <b>TAG</b>, the <b>docker image ls</b> command lists all images in the given repository.</p>

<pre>docker image ls java
</pre>

<p>The <b>[REPOSITORY[:TAG]]</b> value must be an &quot;exact match&quot;. This means that, for example, <b>docker image ls jav</b> does not match the image <b>java</b>.</p>

<p>If both <b>REPOSITORY</b> and <b>TAG</b> are provided, only images matching that repository and tag are listed. To find all local images in the &quot;java&quot; repository with tag &quot;8&quot; you can use:</p>

<pre>docker image ls java:8
</pre>

<p>To get a verbose list of images which contains all the intermediate images used in builds use <b>-a</b>:</p>

<pre>docker image ls -a
</pre>

<p>Previously, the docker image ls command supported the --tree and --dot arguments, which displayed different visualizations of the image data. Docker core removed this functionality in the 1.7 version. If you liked this functionality, you can still find it in the third-party dockviz tool: https://github.com/justone/dockviz.</p>
 <h2>Listing images in a desired format</h2>
<p>When using the --format option, the image command will either output the data exactly as the template declares or, when using the <b>table</b> directive, will include column headers as well. You can use special characters like <b>\t</b> for inserting tab spacing between columns. The <b>json</b> directive outputs objects in JSON format.</p>

<p>The following example uses a template without headers and outputs the ID and Repository entries separated by a colon for all images:</p>

<pre>docker image ls --format &quot;{{.ID}}: {{.Repository}}&quot;
77af4d6b9913: &lt;none&gt;
b6fa739cedf5: commit
78a85c484bad: ipbabble
30557a29d5ab: docker
5ed6274db6ce: &lt;none&gt;
746b819f315e: postgres
746b819f315e: postgres
746b819f315e: postgres
746b819f315e: postgres
</pre>

<p>To list all images with their repository and tag in a table format you can use:</p>

<pre>docker image ls --format &quot;table {{.ID}}\t{{.Repository}}\t{{.Tag}}&quot;
IMAGE ID            REPOSITORY                TAG
77af4d6b9913        &lt;none&gt;                    &lt;none&gt;
b6fa739cedf5        commit                   latest
78a85c484bad        ipbabble                  &lt;none&gt;
30557a29d5ab        docker                    latest
5ed6274db6ce        &lt;none&gt;                    &lt;none&gt;
746b819f315e        postgres                  9
746b819f315e        postgres                  9.3
746b819f315e        postgres                  9.3.5
746b819f315e        postgres                  latest
</pre>

<p>Valid template placeholders are listed above.</p>

<p>To list all images in JSON format you can use:</p>

<pre>docker image ls --format json
{&quot;Containers&quot;:&quot;N/A&quot;,&quot;CreatedAt&quot;:&quot;2021-01-18 11:29:06 +0100 CET&quot;,&quot;CreatedSince&quot;:&quot;24 hours ago&quot;,&quot;Digest&quot;:&quot;\u003cnone\u003e&quot;,&quot;ID&quot;:&quot;fbcf509fa16f&quot;,&quot;Repository&quot;:&quot;docker&quot;,&quot;SharedSize&quot;:&quot;N/A&quot;,&quot;Size&quot;:&quot;235MB&quot;,&quot;Tag&quot;:&quot;stable-dind&quot;,&quot;UniqueSize&quot;:&quot;N/A&quot;}
{&quot;Containers&quot;:&quot;N/A&quot;,&quot;CreatedAt&quot;:&quot;2021-01-18 11:24:48 +0100 CET&quot;,&quot;CreatedSince&quot;:&quot;24 hours ago&quot;,&quot;Digest&quot;:&quot;\u003cnone\u003e&quot;,&quot;ID&quot;:&quot;08656a69ab2b&quot;,&quot;Repository&quot;:&quot;docker-cli-e2e&quot;,&quot;SharedSize&quot;:&quot;N/A&quot;,&quot;Size&quot;:&quot;1.21GB&quot;,&quot;Tag&quot;:&quot;latest&quot;,&quot;UniqueSize&quot;:&quot;N/A&quot;}
{&quot;Containers&quot;:&quot;N/A&quot;,&quot;CreatedAt&quot;:&quot;2021-01-18 10:43:44 +0100 CET&quot;,&quot;CreatedSince&quot;:&quot;24 hours ago&quot;,&quot;Digest&quot;:&quot;\u003cnone\u003e&quot;,&quot;ID&quot;:&quot;abca5c07c1ba&quot;,&quot;Repository&quot;:&quot;docker-cli-dev&quot;,&quot;SharedSize&quot;:&quot;N/A&quot;,&quot;Size&quot;:&quot;608MB&quot;,&quot;Tag&quot;:&quot;latest&quot;,&quot;UniqueSize&quot;:&quot;N/A&quot;}
</pre>
 <h2>Listing only the shortened image IDs</h2>
<p>Listing just the shortened image IDs. This can be useful for some automated tools.</p>

<pre>docker image ls -q
</pre>

 <h2>OPTIONS</h2>
<p><b>-a</b>, <b>--all</b>[=false] 	Show all images (default hides intermediate and dangling images)</p>

<p><b>--digests</b>[=false] 	Show digests</p>

<p><b>-f</b>, <b>--filter</b>= 	Filter output based on conditions provided</p>

<p><b>--format</b>=&quot;&quot; 	Format output using a custom template: 'table': Print output in table format with column headers (default) 'table TEMPLATE': Print output in table format using the given Go template 'json': Print in JSON format 'TEMPLATE': Print output using the given Go template. Refer to https://docs.docker.com/go/formatting/ for more information about formatting output with templates</p>

<p><b>--no-trunc</b>[=false] 	Don't truncate output</p>

<p><b>-q</b>, <b>--quiet</b>[=false] 	Only show image IDs</p>

<p><b>--tree</b>[=false] 	List multi-platform images as a tree (EXPERIMENTAL)</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker-image/">docker-image</a>(1)</b></p>
