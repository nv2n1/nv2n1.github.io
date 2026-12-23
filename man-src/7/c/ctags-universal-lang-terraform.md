---
title: "ctags-universal-lang-terraform(7)"
name: "ctags-universal-lang-terraform"
section: "7"
letter: "c"
url: "/docs/linux/man/7-ctags-universal-lang-terraform/"
description: "ctags-lang-terraform – Random notes about tagging Terraform files with Universal Ctags"
---

<p>ctags-lang-terraform - Random notes about tagging Terraform files with Universal Ctags</p> <h2>SYNOPSIS</h2>
<pre><code>ctags ... --languages=+Terraform ...
ctags ... --language-force=Terraform ...
ctags ... --map-Terraform=+.tf ...
ctags ... --extras=+{reference} --languages=+TerraformVariables ...
ctags ... --extras=+{reference} --language-force=TerraformVariables ...
ctags ... --extras=+{reference} --map-Terraform=+.tfvars ...</code></pre><h2>DESCRIPTION</h2>
<p>This man page gathers random notes about tagging Terraform files.</p> <h2>TIPS</h2> <h3>Extracting variables assigned in Variable definitions</h3>
<p>Specify <b>--extras=+{reference}</b> and <b>--languages=+TerraformVariables</b> to extract variables assigned in variables definitions (<i>*.tfvars</i>). The TerraformVariables parser extracts variables in <i>*.tfvars</i> files with <b>variable</b> kind with <b>assigned</b> role of <b>Terraform</b> language.</p> <h2>VERSIONS</h2> <h3>Change since &quot;0.0&quot;</h3> <dl> 
<dt>•</dt> 
<dd>New kind <b>local</b></dd>
</dl><h2>SEE ALSO</h2>
<p>ctags(1), Configuration Syntax &lt;https://developer.hashicorp.com/terraform/language/syntax/configuration&gt; (&lt;https://developer.hashicorp.com/terraform/language/syntax/configuration&gt;), Variable Definitions (.tfvars) Files &lt;https://developer.hashicorp.com/terraform/language/values/variables#variable-definitions-tfvars-files&gt; (&lt;https://developer.hashicorp.com/terraform/language/values/variables#variable-definitions-tfvars-files&gt;)</p>
