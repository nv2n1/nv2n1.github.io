---
title: "Catmandu::FedoraCommons::Model::describeRepository(3)"
name: "catmandu-fedoracommons-model-describerepository"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fedoracommons-model-describerepository/"
description: "Catmandu::FedoraCommons::Model::describeRepository – Perl model for the Fedora 'describe' method call"
---

<p>Catmandu::FedoraCommons::Model::describeRepository – Perl model for the Fedora 'describe' method call</p> <h2>SYNOPSIS</h2>
<pre><code>  use Catmandu::FedoraCommons;
  my $fedora = Catmandu::FedoraCommons-&gt;new('http://localhost:8080/fedora','fedoraAdmin','fedoraAdmin');
  my $obj = $fedora-&gt;describeRepository()-&gt;parse_content;
  {
    "sampleOAI-URL" : "http://localhost:8080/fedora/oai?verb=Identify",
    "repositoryName" : "Fedora Repository",
    "repositoryOAI-identifier" : {
      "OAI-delimiter" : ":",
      "OAI-namespaceIdentifier" : "localhost",
      "OAI-sample" : "oai:localhost:islandora:100"
    },
    "repositoryBaseURL" : "http://localhost:8080/fedora",
    "sampleAccess-URL" : "http://localhost:8080/fedora/objects/demo:5",
    "adminEmail" : "libservice@ugent.be",
    "repositoryVersion" : "3.7.1",
    "repositoryPID" : {
      "PID-sample" : "islandora:100",
      "PID-delimiter" : ":",
      "PID-namespaceIdentifier" : "islandora",
      "retainPID" : "*"
    },
    "sampleSearch-URL" : "http://localhost:8080/fedora/objects"
  }</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::FedoraCommons</p>
