---
title: "containers-auth.json(5)"
name: "containers-auth-json"
section: "5"
letter: "c"
url: "/docs/linux/man/5-containers-auth-json/"
description: "containers-auth.json – syntax for the registry authentication file"
---

<p>containers-auth.json – syntax for the registry authentication file</p>

 <h2>DESCRIPTION</h2>
<p>A file in JSON format controlling authentication against container image registries. The primary (read/write) file is stored at <b>${XDG_RUNTIME_DIR}/containers/auth.json</b> on Linux; on Windows and macOS, at <b>$HOME/.config/containers/auth.json</b>.</p>

<p>When searching for the credential for a registry, the following files will be read in sequence until the valid credential is found: first reading the primary (read/write) file, or the explicit override using an option of the calling application. If credentials are not present there, the search continues in <b>${XDG_CONFIG_HOME}/containers/auth.json</b> (usually <b>~/.config/containers/auth.json</b>), <b>$HOME/.docker/config.json</b>, <b>$HOME/.dockercfg</b>.</p>

<p>Except for the primary (read/write) file, other files are read-only unless the user, using an option of the calling application, explicitly points at it as an override.</p>
 <h2>FORMAT</h2>
<p>The auth.json file stores, or references, credentials that allow the user to authenticate to container image registries. It is primarily managed by a <b>login</b> command from a container tool such as <b>podman login</b>, <b>buildah login</b>, or <b>skopeo login</b>.</p>

<p>Each entry contains a single hostname (e.g., <b>docker.io</b>) or a namespace (e.g., <b>quay.io/user/image</b>) as a key, and credentials in the form of a base64-encoded string as value of <b>auth</b>. The base64-encoded string contains a concatenation of the username, a colon, and the password.</p>

<p>When checking for available credentials, the relevant repository is matched against available keys in its hierarchical order, going from most-specific to least-specific. For example, an image pull for <b>my-registry.local/namespace/user/image:latest</b> will result in a lookup in <b>auth.json</b> in the following order:</p>
<ul> <li><b>my-registry.local/namespace/user/image</b></li> <li><b>my-registry.local/namespace/user</b></li> <li><b>my-registry.local/namespace</b></li> <li><b>my-registry.local</b>  </li>
</ul>
<p>This way it is possible to setup multiple credentials for a single registry which can be distinguished by their path.</p>

<p>The following example shows the values found in auth.json after the user logged in to their accounts on quay.io and docker.io:</p>

<pre>{
	&quot;auths&quot;: {
		&quot;docker.io&quot;: {
			&quot;auth&quot;: &quot;erfi7sYi89234xJUqaqxgmzcnQ2rRFWM5aJX0EC=&quot;
		},
		&quot;quay.io&quot;: {
			&quot;auth&quot;: &quot;juQAqGmz5eR1ipzx8Evn6KGdw8fEa1w5MWczmgY=&quot;
		}
	}
}
</pre>

<p>This example demonstrates how to use multiple paths for a single registry, while preserving a fallback for <b>my-registry.local</b>:</p>

<pre>{
	&quot;auths&quot;: {
		&quot;my-registry.local/foo/bar/image&quot;: {
			&quot;auth&quot;: &quot;…&quot;
		},
		&quot;my-registry.local/foo&quot;: {
			&quot;auth&quot;: &quot;…&quot;
		},
		&quot;my-registry.local&quot;: {
			&quot;auth&quot;: &quot;…&quot;
		},
	}
}
</pre>

<p>An entry can be removed by using a <b>logout</b> command from a container tool such as <b>podman logout</b> or <b>buildah logout</b>.</p>

<p>In addition, credential helpers can be configured for specific registries, and the credentials-helper software can be used to manage the credentials more securely than storing only base64-encoded credentials in <b>auth.json</b>.</p>

<p>When the credential helper is in use on a Linux platform, the auth.json file would contain keys that specify the registry domain, and values that specify the suffix of the program to use (i.e. everything after docker-credential-). For example:</p>

<pre>{
    &quot;auths&quot;: {
        &quot;localhost:5001&quot;: {}
    },
    &quot;credHelpers&quot;: {
		&quot;registry.example.com&quot;: &quot;secretservice&quot;
	}
}
</pre>

<p>For more information on credential helpers, please reference the GitHub docker-credential-helpers project ⟨https://github.com/docker/docker-credential-helpers/releases⟩.</p>

 <h2>SEE ALSO</h2>
<pre>buildah-login(1), buildah-logout(1), podman-login(1), podman-logout(1), skopeo-login(1), skopeo-logout(1)
</pre>

 <h2>HISTORY</h2>
<p>Feb 2020, Originally compiled by Tom Sweeney tsweeney@redhat.com ⟨mailto:tsweeney@redhat.com⟩</p>
