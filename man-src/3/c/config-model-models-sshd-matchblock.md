---
title: "Config::Model::models::Sshd::MatchBlock(3)"
name: "config-model-models-sshd-matchblock"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-models-sshd-matchblock/"
description: "Config::Model::models::Sshd::MatchBlock – Configuration class Sshd::MatchBlock"
---

<p>Config::Model::models::Sshd::MatchBlock – Configuration class Sshd::MatchBlock</p> <h2>DESCRIPTION</h2>
<p>Configuration classes used by Config::Model</p>
<p>Class to represent a Match block inside a sshd_config file.</p>
<p>It's made of a list of conditions to match and a list of parameters to apply to the matched items.</p> <h2>Elements</h2> <h3>Condition</h3>
<p>Specify the condition (User, Group, Host, Address) necessary for this Match block to be applied. <i> Optional. Type node of class Sshd::MatchCondition . </i></p> <h3>Settings</h3>
<p>Defines the sshd_config parameters that will override general settings when all defined User, Group, Host and Address patterns match. <i> Optional. Type node of class Sshd::MatchElement . </i></p> <h2>SEE ALSO</h2>
<ul> <li>cme</li> <li>Config::Model::models::Sshd::MatchCondition</li> <li>Config::Model::models::Sshd::MatchElement</li>
</ul> <h2>AUTHOR</h2>
<dl> 
<dt>Dominique Dumont</dt> 

</dl> <h2>COPYRIGHT</h2>
<dl> 
<dt>2009-2011 Dominique Dumont</dt> 

</dl> <h2>LICENSE</h2>
<dl> 
<dt>LGPL2</dt> 

</dl>
