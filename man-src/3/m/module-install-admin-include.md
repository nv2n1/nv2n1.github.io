---
title: "Module::Install::Admin::Include(3)"
name: "module-install-admin-include"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-install-admin-include/"
description: "Module::Install::Admin::Include – include methods for Module::Install"
---

<p>Module::Install::Admin::Include – include methods for Module::Install</p> <h3>auto_include_dependent_dists</h3>
<p>Grabs everything in this module's build_requires and attempts to include everything (at the whole distribution level) recursively.</p> <h3>include_dependent_dists $package</h3>
<p>Given a module package name, recursively include every package that module needs.</p> <h3>include_one_dist $module</h3>
<p>Given a module name, $module, figures out which modules are in the dist containing that module and copies all those files to ./inc. I bet there's a way to harness smarter logic from PAR.</p>
<p>Given a module name, returns the file on CPAN containing its latest version.</p>
<p>Takes the output of CPAN::Module-&gt;cpan_file and return all the modules that CPAN.pm knows are in that dist. There's probably a better way using CPANPLUS</p>
