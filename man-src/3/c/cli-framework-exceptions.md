---
title: "CLI::Framework::Exceptions(3)"
name: "cli-framework-exceptions"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cli-framework-exceptions/"
description: "CLI::Framework::Exceptions – Exceptions used by CLIF"
---

<p>CLI::Framework::Exceptions – Exceptions used by CLIF</p> <h2>EXCEPTION TYPES</h2>
<p>This package defines the following exception types. These exception objects are created using Exception::Class and are subtypes of Exception::Class::Base.</p> <h3>CLI::Framework::Exception</h3>
<dl> 
<dt>description</dt> 
<dd>General CLIF error</dd> 
<dt>alias</dt> 
<dd>&quot;throw_clif_exception&quot;</dd>
</dl> <h3>CLI::Framework::Exception::AppHookException</h3>
<dl> 
<dt>description</dt> 
<dd>Application hook method failed preconditions</dd> 
<dt>alias</dt> 
<dd>&quot;throw_app_hook_exception&quot;</dd>
</dl> <h3>CLI::Framework::Exception::AppOptsParsingException</h3>
<dl> 
<dt>description</dt> 
<dd>Failed parsing of application options</dd> 
<dt>alias</dt> 
<dd>&quot;throw_app_opts_parse_exception&quot;</dd>
</dl> <h3>CLI::Framework::Exception::AppOptsValidationException</h3>
<dl> 
<dt>description</dt> 
<dd>Failed validation of application options</dd> 
<dt>alias</dt> 
<dd>&quot;throw_app_opts_validation_exception&quot;</dd>
</dl> <h3>CLI::Framework::Exception::AppInitException</h3>
<dl> 
<dt>description</dt> 
<dd>Failed application initialization</dd> 
<dt>alias</dt> 
<dd>&quot;throw_app_init_exception&quot;</dd>
</dl> <h3>CLI::Framework::Exception::InvalidCmdException</h3>
<dl> 
<dt>description</dt> 
<dd>&quot;Invalid command&quot;</dd> 
<dt>alias</dt> 
<dd>&quot;throw_invalid_cmd_exception&quot;</dd>
</dl> <h3>CLI::Framework::Exception::CmdRegistrationException</h3>
<dl> 
<dt>description</dt> 
<dd>Failed command registration</dd> 
<dt>alias</dt> 
<dd>&quot;throw_cmd_registration_exception&quot;</dd>
</dl> <h3>CLI::Framework::Exception::TypeException</h3>
<dl> 
<dt>description</dt> 
<dd>Object is not of the proper type</dd> 
<dt>alias</dt> 
<dd>&quot;throw_type_exception&quot;</dd>
</dl> <h3>CLI::Framework::Exception::CmdOptsParsingException</h3>
<dl> 
<dt>description</dt> 
<dd>Failed parsing of command options</dd> 
<dt>alias</dt> 
<dd>&quot;throw_cmd_opts_parse_exception&quot;</dd>
</dl> <h3>CLI::Framework::Exception::CmdValidationException</h3>
<dl> 
<dt>description</dt> 
<dd>Failed validation of command options/arguments</dd> 
<dt>alias</dt> 
<dd>&quot;throw_cmd_validation_exception&quot;</dd>
</dl> <h3>CLI::Framework::Exception::CmdRunException</h3>
<dl> 
<dt>description</dt> 
<dd>Failure to run command</dd> 
<dt>alias</dt> 
<dd>&quot;throw_cmd_run_exception&quot;</dd>
</dl> <h2>EXPORTS</h2>
<p>All aliases are available for use by client code (but none are exported by default). The ':all' tag causes all of the &quot;alias&quot;es to be exported.</p> <h2>SEE ALSO</h2>
<p>Exception::Class</p>
<p>CLI::Framework::Application</p>
