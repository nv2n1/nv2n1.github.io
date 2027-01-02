---
title: "nix3-registry(1)"
name: "nix3-registry"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nix3-registry/"
description: "nix registry – manage the flake registry"
---

<p><b>Warning</b> <br/> This program is <b></b><b>experimental</b> and its interface is subject to change.</p> <h2>Name</h2>
<p>nix registry - manage the flake registry</p> <h2>Synopsis</h2>
<p>nix registry [option…] subcommand</p><p>where subcommand is one of the following:</p><ul> <li><b></b>nix registry add - add/replace flake in user flake registry  </li> <li><b></b>nix registry list - list available Nix flakes  </li> <li><b></b>nix registry pin - pin a flake to its current version or to the current version of a flake URL  </li> <li><b></b>nix registry remove - remove flake from user flake registry  </li> <li><b></b>nix registry resolve - resolve flake references using the registry</li>
</ul><h2>Description</h2>
<p>nix registry provides subcommands for managing <i>flake</i> <i>registries</i>. Flake registries are a convenience feature that allows you to refer to flakes using symbolic identifiers such as nixpkgs, rather than full URLs such as git://github.com/NixOS/nixpkgs. You can use these identifiers on the command line (e.g. when you do nix run nixpkgs#hello) or in flake input specifications in flake.nix files. The latter are automatically resolved to full URLs and recorded in the flake’s flake.lock file.</p>
<p>In addition, the flake registry allows you to redirect arbitrary flake references (e.g. github:NixOS/patchelf) to another location, such as a local fork.</p>
<p>There are multiple registries. These are, in order from lowest to highest precedence:</p>
<ul> <li>The global registry, which is a file downloaded from the URL specified by the setting flake-registry. It is cached locally and updated automatically when it’s older than tarball-ttl seconds. The default global registry is kept in <b>a GitHub</b> <b>repository</b>.</li> <li>The system registry, which is shared by all users. The default location is /etc/nix/registry.json. On NixOS, the system registry can be specified using the NixOS option nix.registry.</li> <li>The user registry ~/.config/nix/registry.json. This registry can be modified by commands such as nix registry pin.</li> <li>Overrides specified on the command line using the option --override-flake.</li>
</ul>
<p>Note that the system and user registries are not used to resolve flake references in flake.nix. They are only used to resolve flake references on the command line.</p> <h2>Registry format</h2>
<p>A registry is a JSON file with the following format:</p>

<pre>{
  &quot;version&quot;: 2,
  &quot;flakes&quot;: [
    {
      &quot;from&quot;: {
        &quot;type&quot;: &quot;indirect&quot;,
        &quot;id&quot;: &quot;nixpkgs&quot;
      },
      &quot;to&quot;: {
        &quot;type&quot;: &quot;github&quot;,
        &quot;owner&quot;: &quot;NixOS&quot;,
        &quot;repo&quot;: &quot;nixpkgs&quot;
      }
    },
    ...
  ]
}
</pre>
<p>That is, it contains a list of objects with attributes from and to, both of which contain a flake reference in attribute representation. (For example, {&quot;type&quot;: &quot;indirect&quot;, &quot;id&quot;: &quot;nixpkgs&quot;} is the attribute representation of nixpkgs, while {&quot;type&quot;: &quot;github&quot;, &quot;owner&quot;: &quot;NixOS&quot;, &quot;repo&quot;: &quot;nixpkgs&quot;} is the attribute representation of github:NixOS/nixpkgs.)</p>
<p>Given some flake reference <i>R</i>, a registry entry is used if its from flake reference <i>matches</i> <i>R</i>. <i>R</i> is then replaced by the <i>unification</i> of the to flake reference with <i>R</i>.</p> <h2>Matching</h2>
<p>The from flake reference in a registry entry <i>matches</i> some flake reference <i>R</i> if the attributes in from are the same as the attributes in R. For example:</p>
<ul> <li>nixpkgs matches with nixpkgs.</li> <li>nixpkgs matches with nixpkgs/nixos-20.09.</li> <li>nixpkgs/nixos-20.09 does not match with nixpkgs.</li> <li>nixpkgs does not match with git://github.com/NixOS/patchelf.</li>
</ul> <h2>Unification</h2>
<p>The to flake reference in a registry entry is <i>unified</i> with some flake reference <i>R</i> by taking to and applying the rev and ref attributes from <i>R</i>, if specified. For example:</p>
<ul> <li>github:NixOS/nixpkgs unified with nixpkgs produces github:NixOS/nixpkgs.</li> <li>github:NixOS/nixpkgs unified with nixpkgs/nixos-20.09 produces github:NixOS/nixpkgs/nixos-20.09.</li> <li>github:NixOS/nixpkgs/master unified with nixpkgs/nixos-20.09 produces github:NixOS/nixpkgs/nixos-20.09.</li>
</ul> <h2>Options</h2> <h3>Logging-related options</h3>
<dl> 
<dt>•</dt> 
<dd><b></b>--debug</dd>
<dd>Set the logging verbosity level to ‘debug’.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--log-format <i>format</i></dd>
<dd>Set the format of log output; one of raw, internal-json, bar or bar-with-logs.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--print-build-logs / -L</dd>
<dd>Print full build logs on standard error.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--quiet</dd>
<dd>Decrease the logging verbosity level.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--verbose / -v</dd>
<dd>Increase the logging verbosity level.</dd></dl> <h3>Miscellaneous global options</h3>
<dl> 
<dt>•</dt> 
<dd><b></b>--help</dd>
<dd>Show usage information.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--offline</dd>
<dd>Disable substituters and consider all previously downloaded files up-to-date.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--option <i>name</i> <i>value</i></dd>
<dd>Set the Nix configuration setting <i>name</i> to <i>value</i> (overriding nix.conf).</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--refresh</dd>
<dd>Consider all previously downloaded files out-of-date.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--version</dd>
<dd>Show version information.</dd></dl> <p><b>Note</b></p>
<p>See <b></b>man nix.conf for overriding configuration settings with command line flags.</p>
