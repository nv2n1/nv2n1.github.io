---
title: "podman-image-search(1)"
name: "podman-image-search"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-image-search/"
description: "podman-search – Search a registry for an image"
---

<p>podman-search – Search a registry for an image</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman search [options] term</code></pre><h2>DESCRIPTION</h2>
<p><b>podman search</b> searches a registry or a list of registries for a matching image. The user can specify which registry to search by prefixing the registry in the search term (e.g., <b>registry.fedoraproject.org/fedora</b>). By default, all unqualified-search registries in <b>containers-registries.conf(5)</b> are used.</p>

<p>The default number of results is 25. The number of results can be limited using the <b>--limit</b> flag. If more than one registry is being searched, the limit is applied to each registry. The output can be filtered using the <b>--filter</b> flag. To get all available images in a registry without a specific search term, the user can just enter the registry name with a trailing &quot;/&quot; (example <b>registry.fedoraproject.org/</b>).</p>

<p>Note that <b>podman search</b> is not a reliable way to determine the presence or existence of an image. The search behavior of the v1 and v2 Docker distribution API is specific to the implementation of each registry. Some registries may not support searching at all. Further note that searching without a search term only works for registries that implement the v2 API.</p>

<p><b>podman [GLOBAL OPTIONS]</b></p>

<p><b>podman search [GLOBAL OPTIONS]</b></p>

<p><b>podman search [OPTIONS] TERM</b></p>
 <h2>OPTIONS</h2> <h3><b>--authfile</b>=<i>path</i></h3>
<p>Path of the authentication file. Default is <b>${XDG_RUNTIME_DIR}/containers/auth.json</b> on Linux, and <b>$HOME/.config/containers/auth.json</b> on Windows/macOS. The file is created by <b>podman login</b>. If the authorization state is not found there, <b>$HOME/.docker/config.json</b> is checked, which is set using <b>docker login</b>.</p>

<p>Note: There is also the option to override the default path of the authentication file by setting the <b>REGISTRY_AUTH_FILE</b> environment variable. This can be done with <b>export REGISTRY_AUTH_FILE=</b><i>path</i><b></b><i>.</i></p>
 <h3><b>--cert-dir</b>=<i>path</i></h3>
<p>Use certificates at <i>path</i> (*.crt, *.cert, *.key) to connect to the registry. (Default: /etc/containers/certs.d) For details, see <b>containers-certs.d(5)</b>. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)</p>
 <h3><b>--compatible</b></h3>
<p>After the name and the description, also show the stars, official and automated descriptors as Docker does. Podman does not show these descriptors by default since they are not supported by most public container registries.</p>
 <h3><b>--creds</b>=<i>[username[:password]]</i></h3>
<p>The [username[:password]] to use to authenticate with the registry, if required. If one or both values are not supplied, a command line prompt appears and the value can be entered. The password is entered without echo.</p>

<p>Note that the specified credentials are only used to authenticate against target registries. They are not used for mirrors or when the registry gets rewritten (see <b>containers-registries.conf(5)</b>); to authenticate against those consider using a <b>containers-auth.json(5)</b> file.</p>
 <h3><b>--filter</b>, <b>-f</b>=<i>filter</i></h3>
<p>Filter output based on conditions provided (default [])</p>

<p>Supported filters are:</p>
<ul> <li>stars (int) - minimum number of stars required for images to show</li> <li>is-automated (boolean - true | false) - is the image automated or not</li> <li>is-official (boolean - true | false) - is the image official or not  </li>
</ul> <h3><b>--format</b>=<i>format</i></h3>
<p>Change the output format to a Go template</p>

<p>Valid placeholders for the Go template are listed below:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b></b><b>Placeholder</b><b></b><b></b></td> <td><b></b><b>Description</b><b></b><b></b></td> </tr> <tr> <td>.Automated</td> <td>&quot;[OK]&quot; if image is automated</td> </tr> <tr> <td>.Description</td> <td>Image description</td> </tr> <tr> <td>.Index</td> <td>Registry</td> </tr> <tr> <td>.Name</td> <td>Image name</td> </tr> <tr> <td>.Official</td> <td>&quot;[OK]&quot; if image is official</td> </tr> <tr> <td>.Stars</td> <td>Star count of image</td> </tr> <tr> <td>.Tag</td> <td>Repository tag</td> </tr>
</table>

<p>Note: use .Tag only if the --list-tags is set.</p>
 <h3><b>--help</b>, <b>-h</b></h3>
<p>Print usage statement</p>
 <h3><b>--limit</b>=<i>limit</i></h3>
<p>Limit the number of results (default 25). Note: The results from each registry is limited to this value. Example if limit is 10 and two registries are being searched, the total number of results is 20, 10 from each (if there are at least 10 matches in each). The order of the search results is the order in which the API endpoint returns the results.</p>
 <h3><b>--list-tags</b></h3>
<p>List the available tags in the repository for the specified image. <b>Note:</b> --list-tags requires the search term to be a fully specified image name. The result contains the Image name and its tag, one line for every tag associated with the image.</p>
 <h3><b>--no-trunc</b></h3>
<p>Do not truncate the output (default <i>false</i>).</p>
 <h3><b>--tls-verify</b></h3>
<p>Require HTTPS and verify certificates when contacting registries (default: <b>true</b>). If explicitly set to <b>true</b>, TLS verification is used. If set to <b>false</b>, TLS verification is not used. If not specified, TLS verification is used unless the target registry is listed as an insecure registry in <b>containers-registries.conf(5)</b></p>
 <h2>EXAMPLES</h2>
<p>Search for images containing the specified name, returning the first three images from each defined registry.</p>

<pre>$ podman search --limit 3 fedora
NAME                                           DESCRIPTION
registry.fedoraproject.org/f29/fedora-toolbox
registry.fedoraproject.org/f30/fedora-toolbox
registry.fedoraproject.org/f31/fedora-toolbox
docker.io/library/fedora                       Official Docker builds of Fedora
docker.io/kasmweb/fedora-37-desktop            Fedora 37 desktop for Kasm Workspaces
docker.io/kasmweb/fedora-38-desktop            Fedora 38 desktop for Kasm Workspaces
quay.io/fedora/fedora
quay.io/containerdisks/fedora                  # Fedora Containerdisk Images  &lt;img src=&quot;htt...
quay.io/fedora/fedora-minimal
</pre>

<p>Note that the Stars, Official and Automated descriptors are only available on Docker Hub and are hence not displayed by default.</p>

<pre>$ podman search --format &quot;{{.Name}}\t{{.Stars}}\t{{.Official}}&quot; alpine --limit 3
docker.io/library/alpine       7956        [OK]
docker.io/alpine/git           192
docker.io/anapsix/alpine-java  474
quay.io/libpod/alpine          0
quay.io/vqcomms/alpine-tools   0
quay.io/wire/alpine-deps       0
</pre>

<p>Search and list tags for the specified image returning the first four images from each defined registry.</p>

<pre>$ podman search --list-tags registry.access.redhat.com/ubi8 --limit 4
NAME                             TAG
registry.access.redhat.com/ubi8  8.4-211
registry.access.redhat.com/ubi8  8.4-206.1626828523-source
registry.access.redhat.com/ubi8  8.4-199
registry.access.redhat.com/ubi8  8.4-211-source
</pre>

<p>Note: This works only with registries that implement the v2 API. If tried with a v1 registry an error is returned.</p>
 <h2>FILES</h2>
<p><b>registries.conf</b> (<b>/etc/containers/registries.conf</b>)</p>

<p>registries.conf is the configuration file which specifies which container registries is consulted when completing image names which do not include a registry or domain portion.</p>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>containers-registries(5)</b></p>
 <h2>HISTORY</h2>
<p>January 2018, Originally compiled by Urvashi Mohnani umohnani@redhat.com ⟨mailto:umohnani@redhat.com⟩</p>
