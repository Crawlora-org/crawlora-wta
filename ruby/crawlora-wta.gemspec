require_relative "lib/crawlora/wta/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-wta"
  spec.version = Crawlora::Wta::VERSION
  spec.summary = "WTA API client for Crawlora (28 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted WTA API. Access tennis rankings, tournament schedules and draws, match statistics, and player records. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=wta-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-wta", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-wta/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
