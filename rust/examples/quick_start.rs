use crawlora_wta::{Client, ModelWtaPlayerObjectResponseDoc, WtaPlayerSearchParams};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .wta
        .player_search(WtaPlayerSearchParams {
            q: Some("Swiatek".to_owned()),
            page_size: Some(3),
            ..Default::default()
        })
        .await?;
    let data: ModelWtaPlayerObjectResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
