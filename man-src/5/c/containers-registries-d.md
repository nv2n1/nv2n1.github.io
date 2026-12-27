---
title: "containers-registries.d(5)"
name: "containers-registries-d"
section: "5"
letter: "c"
url: "/docs/linux/man/5-containers-registries-d/"
description: "containers-registries.d – Directory for various registries configurations"
---

<p>Miloslav Trmač August 2016</p> <h2>NAME</h2>
<p>containers-registries.d - Directory for various registries configurations</p>

 <h2>DESCRIPTION</h2>
<p>The registries configuration directory contains configuration for various registries (servers storing remote container images), and for content stored in them, so that the configuration does not have to be provided in command-line options over and over for every command, and so that it can be shared by all users of containers/image.</p>

<p>By default, the registries configuration directory is <b>$HOME/.config/containers/registries.d</b> if it exists, otherwise <b>/etc/containers/registries.d</b> (unless overridden at compile-time); applications may allow using a different directory instead.</p>
 <h2>Directory Structure</h2>
<p>The directory may contain any number of files with the extension <b>.yaml</b>, each using the YAML format. Other than the mandatory extension, names of the files don’t matter.</p>

<p>The contents of these files are merged together; to have a well-defined and easy to understand behavior, there can be only one configuration section describing a single namespace within a registry (in particular there can be at most one one <b>default-docker</b> section across all files, and there can be at most one instance of any key under the <b>docker</b> section; these sections are documented later).</p>

<p>Thus, it is forbidden to have two conflicting configurations for a single registry or scope, and it is also forbidden to split a configuration for a single registry or scope across more than one file (even if they are not semantically in conflict).</p>
 <h2>Registries, Scopes and Search Order</h2>
<p>Each YAML file must contain a “YAML mapping” (key-value pairs). Two top-level keys are defined:</p>
<dl> 
<dt>•</dt> 
<dd><b>default-docker</b> is the <i>configuration section</i> (as documented below) for registries implementing &quot;Docker Registry HTTP API V2&quot;.  </dd>
</dl>
<p>This key is optional.</p>
<dl> 
<dt>•</dt> 
<dd><b>docker</b> is a mapping, using individual registries implementing &quot;Docker Registry HTTP API V2&quot;, or namespaces and individual images within these registries, as keys; the value assigned to any such key is a <i>configuration section</i>.  </dd>
</dl>
<p>This key is optional.</p>

<p>Scopes matching individual images are named Docker references <i>in the fully expanded form</i>, either <br/> using a tag or digest. For example, <b>docker.io/library/busybox:latest</b> (<i>not</i> <b>busybox:latest</b>).</p>

<p>More general scopes are prefixes of individual-image scopes, and specify a repository (by omitting the tag or digest), <br/> a repository namespace, or a registry host (and a port if it differs from the default).</p>

<p>Note that if a registry is accessed using a hostname+port configuration, the port-less hostname <br/> is <i>not</i> used as parent scope.</p>

<p>When searching for a configuration to apply for an individual container image, only the configuration for the most-precisely matching scope is used; configuration using more general scopes is ignored. For example, if <i>any</i> configuration exists for <b>docker.io/library/busybox</b>, the configuration for <b>docker.io</b> is ignored (even if some element of the configuration is defined for <b>docker.io</b> and not for <b>docker.io/library/busybox</b>).</p>
 <h3>Built-in Defaults</h3>
<p>If no <b>docker</b> section can be found for the container image, and no <b>default-docker</b> section is configured:</p>
<ul> <li>The default directory, <b>/var/lib/containers/sigstore</b> for root and <b>$HOME/.local/share/containers/sigstore</b> for unprivileged user, will be used for reading and writing signatures.</li> <li>Sigstore attachments will not be read/written.  </li>
</ul> <h2>Individual Configuration Sections</h2>
<p>A single configuration section is selected for a container image using the process described above. The configuration section is a YAML mapping, with the following keys:</p>

<dl> 
<dt>•</dt> 
<dd><b>lookaside-staging</b> defines an URL of of the signature storage, used for editing it (adding or deleting signatures).  </dd>
</dl>
<p>This key is optional; if it is missing, <b>lookaside</b> below is used.</p>
<dl> 
<dt>•</dt> 
<dd><b>lookaside</b> defines an URL of the signature storage. This URL is used for reading existing signatures, and if <b>lookaside-staging</b> does not exist, also for adding or removing them.  </dd>
</dl>
<p>This key is optional; if it is missing, no signature storage is defined (no signatures <br/> are download along with images, adding new signatures is possible only if <b>lookaside-staging</b> is defined).</p>
<dl> 
<dt>•</dt> 
<dd><b>use-sigstore-attachments</b> specifies whether sigstore image attachments (signatures, attestations and the like) are going to be read/written along with the image. If disabled, the images are treated as if no attachments exist; attempts to write attachments fail.  </dd>
</dl> <h2>Examples</h2> <h3>Using Containers from Various Origins</h3>
<p>The following demonstrates how to to consume and run images from various registries and namespaces:</p>

<pre>docker:
    registry.database-supplier.com:
        lookaside: https://lookaside.database-supplier.com
    distribution.great-middleware.org:
        lookaside: https://security-team.great-middleware.org/lookaside
    docker.io/web-framework:
        lookaside: https://lookaside.web-framework.io:8080
</pre>
 <h3>Developing and Signing Containers, Staging Signatures</h3>
<p>For developers in <b>example.com</b>:</p>
<ul> <li>Consume most container images using the public servers also used by clients.</li> <li>Use a separate signature storage for an container images in a namespace corresponding to the developers' department, with a staging storage used before publishing signatures.</li> <li>Craft an individual exception for a single branch a specific developer is working on locally.  <pre>docker:
    registry.example.com:
        lookaside: https://registry-lookaside.example.com
    registry.example.com/mydepartment:
        lookaside: https://lookaside.mydepartment.example.com
        lookaside-staging: file:///mnt/mydepartment/lookaside-staging
    registry.example.com/mydepartment/myproject:mybranch:
        lookaside: http://localhost:4242/lookaside
        lookaside-staging: file:///home/useraccount/webroot/lookaside
    </pre>  </li>
</ul> <h3>A Global Default</h3>
<p>If a company publishes its products using a different domain, and different registry hostname for each of them, it is still possible to use a single signature storage server without listing each domain individually. This is expected to rarely happen, usually only for staging new signatures.</p>

<pre>default-docker:
    lookaside-staging: file:///mnt/company/common-lookaside-staging
</pre>

 <h2>AUTHORS</h2>
<p>Miloslav Trmač mitr@redhat.com ⟨mailto:mitr@redhat.com⟩</p>
