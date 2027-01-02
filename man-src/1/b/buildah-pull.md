---
title: "buildah-pull(1)"
name: "buildah-pull"
section: "1"
letter: "b"
url: "/docs/linux/man/1-buildah-pull/"
description: "buildah-pull – Pull an image from a registry."
---

<p>buildah-pull – Pull an image from a registry.</p>
 <h2>SYNOPSIS</h2>
<pre><code>buildah pull [options] image</code></pre><h2>DESCRIPTION</h2>
<p>Pulls an image based upon the specified input. It supports all transports from <b><a href="/docs/linux/man/5-containers-transports/">containers-transports</a>(5)</b> (see examples below). If no transport is specified, the input is subject to short-name resolution (see <b><a href="/docs/linux/man/5-containers-registries-conf/">containers-registries.conf</a>(5)</b>) and the <b>docker</b> (i.e., container registry) transport is used.</p>
 <h3>DEPENDENCIES</h3>
<p>Buildah resolves the path to the registry to pull from by using the /etc/containers/registries.conf file, <a href="/docs/linux/man/5-containers-registries-conf/">containers-registries.conf</a>(5). If the <b>buildah pull</b> command fails with an &quot;image not known&quot; error, first verify that the registries.conf file is installed and configured appropriately.</p>
 <h2>RETURN VALUE</h2>
<p>The image ID of the image that was pulled. On error 1 is returned.</p>
 <h2>OPTIONS</h2>
<p><b>--all-tags</b>, <b>-a</b></p>

<p>All tagged images in the repository will be pulled.</p>

<p><b>--arch</b>=&quot;ARCH&quot;</p>

<p>Set the ARCH of the image to be pulled to the provided value instead of using the architecture of the host. (Examples: arm, arm64, 386, amd64, ppc64le, s390x)</p>

<p><b>--authfile</b> <i>path</i></p>

<p>Path of the authentication file. Default is ${XDG_RUNTIME_DIR}/containers/auth.json. See <a href="/docs/linux/man/5-containers-auth-json/">containers-auth.json</a>(5) for more information. This file is created using <b>buildah login</b>.</p>

<p>If the authorization state is not found there, $HOME/.docker/config.json is checked, which is set using <b>docker login</b>.</p>

<p>Note: You can also override the default path of the authentication file by setting the REGISTRY_AUTH_FILE environment variable. <b>export REGISTRY_AUTH_FILE=path</b></p>

<p><b>--cert-dir</b> <i>path</i></p>

<p>Use certificates at <i>path</i> (*.crt, *.cert, *.key) to connect to the registry. The default certificates directory is <i>/etc/containers/certs.d</i>.</p>

<p><b>--creds</b> <i>creds</i></p>

<p>The [username[:password]] to use to authenticate with the registry if required. If one or both values are not supplied, a command line prompt will appear and the value can be entered. The password is entered without echo.</p>

<p><b>--decryption-key</b> <i>key[:passphrase]</i></p>

<p>The [key[:passphrase]] to be used for decryption of images. Key can point to keys and/or certificates. Decryption will be tried with all keys. If the key is protected by a passphrase, it is required to be passed in the argument and omitted otherwise.</p>

<p><b>--os</b>=&quot;OS&quot;</p>

<p>Set the OS of the image to be pulled instead of using the current operating system of the host.</p>

<p><b>--platform</b>=&quot;OS/ARCH[/VARIANT]&quot;</p>

<p>Set the OS/ARCH of the image to be pulled to the provided value instead of using the current operating system and architecture of the host (for example <b>linux/arm</b>).</p>

<p>OS/ARCH pairs are those used by the Go Programming Language. In several cases the ARCH value for a platform differs from one produced by other tools such as the <b>arch</b> command. Valid OS and architecture name combinations are listed as values for $GOOS and $GOARCH at https://golang.org/doc/install/source#environment, and can also be found by running <b>go tool dist list</b>.</p>

<p><b>NOTE:</b> The <b>--platform</b> option may not be used in combination with the <b>--arch</b>, <b>--os</b>, or <b>--variant</b> options.</p>

<p><b>--policy</b>=<b>always</b>|<b>missing</b>|<b>never</b>|<b>newer</b></p>

<p>Pull image policy. The default is <b>missing</b>.</p>
<ul> <li><b>always</b>: Always pull the image and throw an error if the pull fails.</li> <li><b>missing</b>: Pull the image only if it could not be found in the local containers storage. Throw an error if no image could be found and the pull fails.</li> <li><b>never</b>: Never pull the image but use the one from the local containers storage. Throw an error if no image could be found.</li> <li><b>newer</b>: Pull if the image on the registry is newer than the one in the local containers storage. An image is considered to be newer when the digests are different. Comparing the time stamps is prone to errors. Pull errors are suppressed if a local image was found.  </li>
</ul>
<p><b>--quiet</b>, <b>-q</b></p>

<p>If an image needs to be pulled from the registry, suppress progress output.</p>

<p><b>--remove-signatures</b></p>

<p>Don't copy signatures when pulling images.</p>

<p><b>--retry</b> <i>attempts</i></p>

<p>Number of times to retry in case of failure when performing pull of images from registry.</p>

<p>Defaults to <b>3</b>.</p>

<p><b>--retry-delay</b> <i>duration</i></p>

<p>Duration of delay between retry attempts in case of failure when performing pull of images from registry.</p>

<p>Defaults to <b>2s</b>.</p>

<p><b>--tls-verify</b> <i>bool-value</i></p>

<p>Require HTTPS and verification of certificates when talking to container registries (defaults to true). TLS verification cannot be used when talking to an insecure registry.</p>

<p><b>--variant</b>=&quot;&quot;</p>

<p>Set the architecture variant of the image to be pulled.</p>
 <h2>EXAMPLE</h2>
<p>buildah pull imagename</p>

<p>buildah pull docker://myregistry.example.com/imagename</p>

<p>buildah pull docker-daemon:imagename:imagetag</p>

<p>buildah pull docker-archive:filename</p>

<p>buildah pull oci-archive:filename</p>

<p>buildah pull dir:directoryname</p>

<p>buildah pull --tls-verify=false myregistry/myrepository/imagename:imagetag</p>

<p>buildah pull --creds=myusername:mypassword --cert-dir ~/auth myregistry/myrepository/imagename:imagetag</p>

<p>buildah pull --authfile=/tmp/auths/myauths.json myregistry/myrepository/imagename:imagetag</p>

<p>buildah pull --arch=aarch64 myregistry/myrepository/imagename:imagetag</p>

<p>buildah pull --arch=arm --variant=v7 myregistry/myrepository/imagename:imagetag</p>
 <h2>ENVIRONMENT</h2>
<p><b>BUILD_REGISTRY_SOURCES</b></p>

<p>BUILD_REGISTRY_SOURCES, if set, is treated as a JSON object which contains lists of registry names under the keys <b>insecureRegistries</b>, <b>blockedRegistries</b>, and <b>allowedRegistries</b>.</p>

<p>When pulling an image from a registry, if the name of the registry matches any of the items in the <b>blockedRegistries</b> list, the image pull attempt is denied. If there are registries in the <b>allowedRegistries</b> list, and the registry's name is not in the list, the pull attempt is denied.</p>

<p><b>TMPDIR</b> The TMPDIR environment variable allows the user to specify where temporary files are stored while pulling and pushing images. Defaults to '/var/tmp'.</p>
 <h2>FILES</h2>
<p><b>registries.conf</b> (<b>/etc/containers/registries.conf</b>)</p>

<p>registries.conf is the configuration file which specifies which container registries should be consulted when completing image names which do not include a registry or domain portion.</p>

<p><b>policy.json</b> (<b>/etc/containers/policy.json</b>)</p>

<p>Signature policy file. This defines the trust policy for container images. Controls which container registries can be used for image, and whether or not the tool should trust the images.</p>
 <h2>SEE ALSO</h2>
<p>buildah(1), buildah-from(1), buildah-login(1), <a href="/docs/linux/man/1-docker-login/">docker-login</a>(1), <a href="/docs/linux/man/5-containers-policy-json/">containers-policy.json</a>(5), <a href="/docs/linux/man/5-containers-registries-conf/">containers-registries.conf</a>(5), <a href="/docs/linux/man/5-containers-transports/">containers-transports</a>(5), <a href="/docs/linux/man/5-containers-auth-json/">containers-auth.json</a>(5)</p>
